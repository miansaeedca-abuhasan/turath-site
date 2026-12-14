package org.turath.salat

import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import android.app.*
import android.content.*
import android.content.pm.ServiceInfo
import android.media.AudioAttributes
import android.media.AudioManager
import android.media.MediaPlayer
import android.media.RingtoneManager
import android.net.Uri
import android.os.Build
import android.os.IBinder
import java.time.*
import org.turath.salat.ui.LocalMasjid

/** one thing to do at a time: an adhan, a reminder, the phone on / off vibrate … */
data class Ev(val at: ZonedDateTime, val kind: String, val p: P? = null, val snd: Snd = Snd.SILENT, val text: String = "", val extra: Long = 0)

object Events {
    /** everything due from `from` over the next days, in order */
    fun list(ctx: Context, from: ZonedDateTime, days: Int = 3): List<Ev> {
        val pr = Prefs(ctx); val place = pr.place ?: return emptyList()
        Tr.lang = pr.lang.ifEmpty { "en" }
        val zone = Schedule.zone(place)
        val start = from.withZoneSameInstant(zone).toLocalDate().minusDays(1)
        val out = mutableListOf<Ev>()
        val wins = mutableListOf<Pair<ZonedDateTime, ZonedDateTime>>()
        for (i in 0..days) {
            val d = start.plusDays(i.toLong())
            val t = Schedule.day(pr, place, d)
            val h0 = Schedule.hijriOf(pr, d)
            // in Ramadan the night after this day's maghrib is Ramadan when the next day is (taraweeh after Isha)
            val ramadanNight = Schedule.hijriOf(pr, d.plusDays(1)).month == 9
            for (p in FIVE) {
                // Friday's Dhuhr is Jumu'ah: its own adhan, unless Dhuhr is set to silent / notification only
                val s = pr.sound(p).let { if (p == P.DHUHR && d.dayOfWeek == DayOfWeek.FRIDAY && it != Snd.SILENT && it != Snd.NOTIFY) pr.jumuahSound else it }
                if (s != Snd.SILENT) out += Ev(t[p], "prayer", p, s)
                // the phone on vibrate for this prayer (on Fridays Dhuhr's own setting is replaced by the Jumu'ah one)
                val vk = if (p == P.DHUHR && d.dayOfWeek == DayOfWeek.FRIDAY) "JUMUAH" else p.name
                if (pr.vibOn(vk) && pr.vibLen(vk) > 0) wins += VibWin.window(pr, vk, t[p], d, zone, ramadanNight || h0.month == 9)
            }
            for (p in listOf(P.ISHRAQ, P.CHASHT, P.TAHAJJUD)) {
                val s = pr.sound(p)
                if (s != Snd.SILENT) out += Ev(t[p], "nafl", p, s)
            }
            // fasting days
            val h = Schedule.hijriOf(pr, d)
            val key = "${h.year}-${h.month}"
            val dow = d.dayOfWeek
            if (pr.fastDay(d)) {
                out += Ev(t[P.FAJR].minusMinutes(pr.suhoorBefore.toLong()), "suhoor", P.FAJR, pr.suhoorSound)
                out += Ev(t[P.MAGHRIB].minusMinutes(pr.iftarBefore.toLong()), "iftar", P.MAGHRIB, Snd.NOTIFY, extra = t[P.MAGHRIB].toInstant().toEpochMilli())
                out += Ev(t[P.MAGHRIB].minusMinutes(pr.iftarBefore.toLong()), "widget")
            }
            // the evening before the 13th: ask whether to fast the white days
            if (pr.beed && h.day == 12 && !pr.beedAccepted(key) && !pr.beedDeclined(key))
                out += Ev(t[P.ISHA].plusMinutes(10), "beedask", text = key)
            // the first night of a hijri month: the du'a of the new moon, 30 minutes after Maghrib (read on the widget for some hours)
            if (pr.hilalDua && Schedule.hijriOf(pr, d.plusDays(1)).day == 1) {
                out += Ev(t[P.MAGHRIB].plusMinutes(30), "hilal", P.MAGHRIB, Snd.DUA_HILAL)
                out += Ev(t[P.MAGHRIB].plusMinutes(Hilal.HOURS * 60L + 1), "widget")
            }
            // salawat: Thursday from 40 minutes after Maghrib until an hour after Isha (three times); Friday from Fajr until Maghrib, every two hours
            if (pr.salJumuah) {
                // never during a prayer: from the adhan until some minutes after the iqamah (on Friday the Jumu'ah prayer is longer); a time that falls inside moves to just after it
                fun afterPrayer(at: ZonedDateTime): ZonedDateTime {
                    var x = at
                    for (p in FIVE) {
                        val fri = p == P.DHUHR && dow == java.time.DayOfWeek.FRIDAY
                        val iq = if (fri) LocalMasjid.jumuah(pr).minOrNull() ?: -1 else LocalMasjid.iqamah(pr, p.name)
                        val a = t[p]
                        val core = if (iq >= 0) d.atTime(iq / 60, iq % 60).atZone(zone) else a.plusMinutes(if (fri) 30 else 12)
                        val b = (if (core.isAfter(a)) core else a.plusMinutes(12)).plusMinutes(if (fri) 45 else 20)
                        if (!x.isBefore(a) && x.isBefore(b)) x = b.plusMinutes(2)
                    }
                    return x
                }
                if (dow == java.time.DayOfWeek.THURSDAY) {
                    val a = t[P.MAGHRIB].plusMinutes(40); val b = t[P.ISHA].plusMinutes(60)
                    if (b.isAfter(a)) for (k in 0..2) out += Ev(afterPrayer(a.plusSeconds(java.time.Duration.between(a, b).seconds * k / 2)), "salawat", null, Snd.DUROOD_JUMUAH, "thu")
                } else if (dow == java.time.DayOfWeek.FRIDAY) {
                    var at = t[P.FAJR].plusHours(2)
                    val pause = Durood.pauseWindow(pr, d, t, zone)
                    while (at.isBefore(t[P.MAGHRIB].minusMinutes(15))) {
                        val x = afterPrayer(at)
                        // from Jumu'ah until the Asr vibration time (two or more Jumu'ah prayers): none
                        if (pause == null || x.isBefore(pause.first) || !x.isBefore(pause.second)) out += Ev(x, "salawat", null, Snd.DUROOD_JUMUAH, "fri")
                        at = at.plusHours(2)
                    }
                }
            }
            // before / after each prayer
            for (p in FIVE) {
                if (pr.before(p) > 0) out += Ev(t[p].minusMinutes(pr.before(p).toLong()), "custom", p, pr.prePostSound, Tr.num(pr.before(p)) + " " + Tr["min"] + " " + Tr["before"] + " " + Tr.pf(p, d))
                if (pr.after(p) > 0) out += Ev(t[p].plusMinutes(pr.after(p).toLong()), "custom", p, pr.prePostSound, Tr.num(pr.after(p)) + " " + Tr["min"] + " " + Tr["after"] + " " + Tr.pf(p, d))
            }
            // takbirat (Snd.TAKBIRAT): Eid al-Fitr from Maghrib of its night until the Eid prayer; the ten days of Dhul-Hijjah now and then;
            // after each prayer from Fajr of Arafah to Asr of the 13th
            val tk = Snd.TAKBIRAT
            if (pr.takbirFitr) {
                if (Schedule.hijriOf(pr, d.plusDays(1)).let { it.month == 10 && it.day == 1 }) {
                    out += Ev(t[P.MAGHRIB].plusMinutes(5), "custom", P.MAGHRIB, tk, Tr["takbirFitr"]); out += Ev(t[P.ISHA].plusMinutes(15), "custom", P.ISHA, tk, Tr["takbirFitr"])
                }
                if (h.month == 10 && h.day == 1) { out += Ev(t[P.FAJR].plusMinutes(20), "custom", P.FAJR, tk, Tr["takbirFitr"]); out += Ev(t[P.SUNRISE].plusMinutes(10), "custom", P.SUNRISE, tk, Tr["takbirFitr"]) }
            }
            if (h.month == 12) {
                val afterPrayers = pr.takbirTashreeq && h.day in 9..13
                if (pr.takbirHijjah && h.day in 1..13 && !afterPrayers) {
                    out += Ev(t[P.SUNRISE].plusMinutes(90), "custom", P.SUNRISE, tk, Tr["takbirHijjah"]); out += Ev(t[P.ASR].plusMinutes(30), "custom", P.ASR, tk, Tr["takbirHijjah"])
                }
                if (afterPrayers) for (p in FIVE) if (!(h.day == 13 && (p == P.MAGHRIB || p == P.ISHA)))
                    out += Ev(t[p].plusMinutes(10), "custom", p, tk, Tr["takbirAfter"])
            }
            // morning and evening adhkar (a notification)
            if (pr.azkarMorning) out += Ev(t[P.FAJR].plusMinutes(25), "custom", P.FAJR, Snd.NOTIFY, Tr["azkarM"])
            if (pr.azkarEvening) out += Ev(t[P.ASR].plusMinutes(30), "custom", P.ASR, Snd.NOTIFY, Tr["azkarE"])
            // the user's own events in the calendar
            for (c in pr.events) if (c.on && c.on(d, h)) {
                val at = if (c.base != null) t[c.base].plusMinutes(c.offset.toLong()) else d.atStartOfDay(zone).plusMinutes(maxOf(0, c.atMin).toLong())
                out += Ev(at, "custom", c.base, c.sound, c.label.ifEmpty { Tr["event"] }, c.id)
            }
            // the user's own reminders
            for (r in pr.reminders) if (r.on && (r.days shr (dow.value - 1)) and 1 == 1) for (b in r.bases)
                out += Ev(t[b].plusMinutes(r.minutes.toLong()), "custom", b, r.sound, r.label.ifEmpty { Tr.num(kotlin.math.abs(r.minutes)) + " " + Tr["min"] + " " + (if (r.minutes < 0) Tr["before"] else Tr["after"]) + " " + Tr.pf(b, d) }, r.id)
            // a notification before sunrise, at sunrise (forbidden time begins) and at the zawal time (forbidden time begins)
            out += Ev(t[P.SUNRISE].minusMinutes(15), "info", P.FAJR, text = "sunSoon", extra = t[P.SUNRISE].toInstant().toEpochMilli())
            out += (t.forbidden.firstOrNull { it.first == t[P.SUNRISE] }?.second ?: t[P.SUNRISE].plusMinutes(20)).let { Ev(t[P.SUNRISE], "info", P.SUNRISE, text = "sunNow", extra = it.toInstant().toEpochMilli()) }
            t.forbidden.firstOrNull { it.first == t[P.ZAWAL] }?.let { out += Ev(it.first, "info", P.ZAWAL, text = "zawalNow", extra = it.second.toInstant().toEpochMilli()) }
            // the widget blinks in the forbidden times: refresh when they begin and end
            for (f in t.forbidden) { out += Ev(f.first, "widget"); out += Ev(f.second, "widget") }
            out += Ev(t[P.SUNRISE].minusMinutes(15), "widget")
            out += Ev(t[P.MAGHRIB].minusMinutes(15), "widget")
            // the widget shows the next prayer: refresh at each prayer and at midnight
            for (p in listOf(P.FAJR, P.SUNRISE, P.DHUHR, P.ASR, P.MAGHRIB, P.ISHA)) { out += Ev(t[p], "widget"); out += Ev(t[p].plusMinutes(1), "widget"); out += Ev(t[p].plusMinutes(30), "widget") }
            out += Ev(d.plusDays(1).atStartOfDay(zone).plusMinutes(1), "widget")
            // the temperature on the widget: fetched every hour
            for (h in 0..23) out += Ev(d.atTime(h, 2).atZone(zone), "weather")
        }
        // vibration windows that touch or overlap are one: the phone must not ring again in the middle of the next window
        val merged = mutableListOf<Pair<ZonedDateTime, ZonedDateTime>>()
        val sorted = wins.sortedBy { it.first }
        for ((i, w0) in sorted.withIndex()) {
            // one prayer's vibration never runs into the next prayer's window
            val nx = sorted.getOrNull(i + 1)
            val w = if (nx != null && w0.second.isAfter(nx.first)) w0.first to nx.first else w0
            if (!w.second.isAfter(w.first)) continue
            val l = merged.lastOrNull()
            if (l != null && !w.first.isAfter(l.second)) merged[merged.size - 1] = l.first to (if (w.second.isAfter(l.second)) w.second else l.second) else merged += w
        }
        for ((a, b) in merged) { out += Ev(a, "vibon", null, extra = b.toInstant().toEpochMilli()); out += Ev(b, "viboff") }
        return out.sortedBy { it.at }
    }
}

/** the vibration window of one prayer: where it starts, how long it may last */
object VibWin {
    fun maxLen(k: String, ramadan: Boolean) = when (k) { "ISHA" -> if (ramadan) 180 else 90; "JUMUAH" -> 90; else -> 60 }
    fun iqamah(pr: Prefs, k: String) = if (k == "JUMUAH") LocalMasjid.jumuah(pr).minOrNull() ?: -1 else LocalMasjid.iqamah(pr, k)
    fun byIq(pr: Prefs, k: String) = iqamah(pr, k) >= 0 && pr.vibByIq(k)
    fun start(pr: Prefs, k: String, begin: ZonedDateTime, d: java.time.LocalDate, zone: java.time.ZoneId): ZonedDateTime {
        val iq = iqamah(pr, k)
        return if (iq >= 0 && pr.vibByIq(k)) d.atTime(iq / 60, iq % 60).atZone(zone).minusMinutes(pr.vibLead(k).toLong())
        else begin.plusMinutes((if (pr.vibAfter(k)) pr.vibFrom(k) else -pr.vibFrom(k)).toLong())
    }
    fun window(pr: Prefs, k: String, begin: ZonedDateTime, d: java.time.LocalDate, zone: java.time.ZoneId, ramadan: Boolean): Pair<ZonedDateTime, ZonedDateTime> {
        val s = start(pr, k, begin, d, zone)
        return s to s.plusMinutes(minOf(pr.vibLen(k), maxLen(k, ramadan)).toLong())
    }
}

object Alarms {
    const val CH_ADHAN = "adhan_v2"; const val CH_INFO = "info_v1"; const val CH_REM = "reminders_quiet"; const val CH_NEXT = "next_prayer"; const val CH_ALARM = "suhoor"; const val CH_IFTAR = "iftar"

    fun channels(ctx: Context) {
        val nm = ctx.getSystemService(NotificationManager::class.java)
        Tr.lang = Prefs(ctx).lang.ifEmpty { "en" }
        runCatching { nm.deleteNotificationChannel("adhan") }
        nm.createNotificationChannel(NotificationChannel(CH_INFO, Tr["infoChannel"], NotificationManager.IMPORTANCE_HIGH).apply { setSound(null, null) })
        nm.createNotificationChannel(NotificationChannel(CH_ADHAN, Tr["prayerTime"], NotificationManager.IMPORTANCE_HIGH).apply { setSound(null, null) })
        // reminders without a sound of their own: a notification with vibration only (no bell)
        nm.createNotificationChannel(NotificationChannel(CH_REM, Tr["remTitle"], NotificationManager.IMPORTANCE_HIGH).apply { setSound(null, null); enableVibration(true) })
        nm.createNotificationChannel(NotificationChannel(CH_NEXT, Tr["nextPrayer"], NotificationManager.IMPORTANCE_LOW).apply { setShowBadge(false) })
        runCatching { nm.deleteNotificationChannel("reminders") }
        nm.createNotificationChannel(NotificationChannel(CH_ALARM, Tr["suhoor"], NotificationManager.IMPORTANCE_HIGH).apply { setSound(null, null) })
        nm.createNotificationChannel(NotificationChannel(CH_IFTAR, Tr["iftar"], NotificationManager.IMPORTANCE_HIGH))
    }

    private fun pi(ctx: Context): PendingIntent =
        PendingIntent.getBroadcast(ctx, 1, Intent(ctx, AlarmReceiver::class.java).setAction("org.turath.salat.TICK"),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)

    /** set the one system alarm for the next thing due */
    fun schedule(ctx: Context) {
        val now = ZonedDateTime.now()
        val next = Events.list(ctx, now).firstOrNull { it.at.isAfter(now.plusSeconds(2)) } ?: return
        val am = ctx.getSystemService(AlarmManager::class.java)
        val ms = next.at.toInstant().toEpochMilli()
        val canExact = Build.VERSION.SDK_INT < 31 || am.canScheduleExactAlarms()
        try {
            if (next.kind == "suhoor" && canExact)
                am.setAlarmClock(AlarmManager.AlarmClockInfo(ms, PendingIntent.getActivity(ctx, 2, Intent(ctx, MainActivity::class.java).putExtra("tab", 0), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)), pi(ctx))
            else if (canExact) am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, ms, pi(ctx))
            else am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, ms, pi(ctx))
        } catch (e: SecurityException) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, ms, pi(ctx))
        }
        // a second alarm, a little later and on its own: if the first one is ever lost, this one does the work again and sets both afresh
        runCatching {
            val wms = minOf(ms + 90_000L, System.currentTimeMillis() + 20 * 60_000L).coerceAtLeast(System.currentTimeMillis() + 60_000L)
            val wpi = PendingIntent.getBroadcast(ctx, 2, Intent(ctx, AlarmReceiver::class.java).setAction("org.turath.salat.WATCH"), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, wms, wpi)
        }
        runCatching { Widget.update(ctx) }
    }

    /** do everything that has become due (since the last run, at most 10 minutes back), then set the next alarm */
    fun fire(ctx: Context) {
        val pr = Prefs(ctx)
        Vibrate.ensure(ctx)
        val now = ZonedDateTime.now()
        val last = pr.sp.getLong("lastDone", 0)
        val lo = maxOf(last, now.minusMinutes(10).toInstant().toEpochMilli())
        val due = Events.list(ctx, now.minusMinutes(15), 2).filter { val m = it.at.toInstant().toEpochMilli(); m > lo && m <= now.toInstant().toEpochMilli() + 3000 }
        pr.sp.edit().putLong("lastDone", now.toInstant().toEpochMilli() + 3000).apply()
        // one sound at a time: the prayer's adhan wins over a reminder at the same minute
        val sound = due.filter { it.snd != Snd.SILENT && it.snd != Snd.NOTIFY && it.kind != "iftar" && it.kind != "widget" }.minByOrNull { listOf("suhoor", "prayer", "nafl", "custom").indexOf(it.kind).let { i -> if (i < 0) 9 else i } }
        // one item that fails must never stop the rest, the widget or the next alarm
        for (e in due) runCatching { handle(ctx, pr, e, e === sound) }
        // the phone must not stay on vibrate after the end of a window (an alarm that came late): ring again when no window is open now
        runCatching {
            val last = Events.list(ctx, now.minusHours(3), 1).filter { (it.kind == "vibon" || it.kind == "viboff") && !it.at.isAfter(now.plusSeconds(3)) }.maxByOrNull { it.at }
            if (last?.kind != "vibon") Vibrate.off(ctx, pr)
        }
        runCatching { Widget.update(ctx) }
        schedule(ctx)
    }

    private fun handle(ctx: Context, pr: Prefs, e: Ev, playSound: Boolean) {
        Tr.lang = pr.lang.ifEmpty { "en" }
        val nm = ctx.getSystemService(NotificationManager::class.java)
        val open = PendingIntent.getActivity(ctx, 3, Intent(ctx, MainActivity::class.java).putExtra("tab", 0), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val place = pr.place
        when (e.kind) {
            "prayer", "nafl", "custom", "suhoor" -> {
                val title = when (e.kind) {
                    "prayer", "nafl" -> Tr["nowIs"].format(place?.name ?: "", Tr.pf(e.p!!, e.at.toLocalDate()).substringBefore(" ("))
                    "suhoor" -> Tr["suhoorTitle"]
                    else -> e.text.ifEmpty { Tr["remTitle"] }
                }
                val body = when (e.kind) {
                    "suhoor" -> if (place != null) Tr["suhoorEnds"] + " " + fmt(pr, Schedule.day(pr, place, e.at.toLocalDate().let { if (e.at.hour >= 12) it.plusDays(1) else it })[P.FAJR]) else ""
                    "prayer", "nafl" -> fmt(pr, e.at)
                    else -> place?.name ?: ""
                }
                // the phone on silent / vibrate: only a notification, unless the adhan is wanted then too (suhoor alarm always rings)
                val quiet = Audio.silentNow(ctx) && e.kind != "suhoor" && !pr.adhanInSilent
                if (playSound && !quiet) SoundService.start(ctx, e.snd, title, body, e.kind == "suhoor", (e.p == P.FAJR && e.kind == "prayer") || (e.p == P.TAHAJJUD && e.snd.adhan))
                else {
                    val ch = if (e.snd == Snd.NOTIFY) CH_REM else CH_ADHAN
                    nm.notify(e.kind.hashCode() + (e.p?.ordinal ?: 0), Notification.Builder(ctx, ch).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                        .setContentTitle(title).setContentText(body).setContentIntent(open).setAutoCancel(true).setTimeoutAfter(10 * 60_000L).build())
                }
            }
            "info" -> {
                nm.notify(5000 + (e.p?.ordinal ?: 0) * 10 + e.text.length, Notification.Builder(ctx, CH_INFO).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                    .setContentTitle(Tr[e.text].format(place?.name ?: "")).setContentText(fmt(pr, e.at)).setContentIntent(open).setAutoCancel(true).setTimeoutAfter(if (e.extra > 0) (e.extra - System.currentTimeMillis()).coerceIn(60_000L, 3600_000L) else 10 * 60_000L).build())
            }
            "iftar" -> {
                // a countdown to maghrib with the du'a of iftar
                val n = Notification.Builder(ctx, CH_IFTAR).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                    .setContentTitle(Tr["duaTime"]).setContentText(Tr["iftarDua"])
                    .setStyle(Notification.BigTextStyle().bigText(Tr["iftarDua"] + "\n" + Tr["iftarDuaSrc"]))
                    .setWhen(e.extra).setShowWhen(true).setUsesChronometer(true).setChronometerCountDown(true)
                    .setTimeoutAfter(e.extra - System.currentTimeMillis() + 10 * 60_000).setContentIntent(open).setAutoCancel(true).build()
                nm.notify(4001, n)
            }
            "beedask" -> {
                fun act(yes: Boolean) = PendingIntent.getBroadcast(ctx, if (yes) 11 else 12,
                    Intent(ctx, ActionReceiver::class.java).setAction(if (yes) "BEED_YES" else "BEED_NO").putExtra("key", e.text),
                    PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
                nm.notify(4002, Notification.Builder(ctx, CH_REM).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                    .setContentTitle(Tr["beedAsk"]).setContentText(Tr["beed"]).setContentIntent(open)
                    .addAction(Notification.Action.Builder(null, Tr["accept"], act(true)).build())
                    .addAction(Notification.Action.Builder(null, Tr["decline"], act(false)).build()).setAutoCancel(true).setTimeoutAfter(6 * 3600_000L).build())
            }
            "hilal" -> {
                val title = Tr["hilalTitle"]; val body = Hilal.text()
                val quiet = Audio.silentNow(ctx) && !pr.adhanInSilent
                if (playSound && !quiet) SoundService.start(ctx, Snd.DUA_HILAL, title, body, false)
                else nm.notify(4003, Notification.Builder(ctx, CH_REM).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                    .setContentTitle(title).setContentText(Tr["hilalAr"]).setStyle(Notification.BigTextStyle().bigText(body)).setContentIntent(open).setAutoCancel(true).setTimeoutAfter(Hilal.HOURS * 3600_000L).build())
                Widget.update(ctx)
            }
            "salawat" -> {
                val title = Tr["salTitle"]; val body = if (e.text == "fri") Tr["salVerse"] else Tr["salThu"]
                val quiet = Audio.silentNow(ctx) && !pr.adhanInSilent
                if (playSound && !quiet) SoundService.start(ctx, Snd.DUROOD_JUMUAH, title, body, false)
                else nm.notify(4004, Notification.Builder(ctx, CH_REM).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                    .setContentTitle(title).setContentText(body.substringBefore("\n")).setStyle(Notification.BigTextStyle().bigText(body)).setContentIntent(open).setAutoCancel(true).setTimeoutAfter(30 * 60_000L).build())
            }
            "vibon" -> Vibrate.on(ctx, pr, e.extra)
            "viboff" -> Vibrate.off(ctx, pr)
            "widget" -> Widget.update(ctx)
            "weather" -> { Weather.refresh(ctx, pr, true); Widget.update(ctx) }
        }
    }

    /** a time of day given in minutes after midnight, in the clock style the user chose */
    fun fmtMin(pr: Prefs, m: Int): String { val x = maxOf(0, m); return fmt(pr, ZonedDateTime.now().withHour(x / 60 % 24).withMinute(x % 60)) }
    fun fmt(pr: Prefs, t: ZonedDateTime): String {
        val h = t.hour; val m = t.minute
        val s = if (pr.h24) "%02d:%02d".format(h, m) else "%d:%02d %s".format(if (h % 12 == 0) 12 else h % 12, m,
            when (Tr.lang) { "ur" -> if (h < 12) "صبح" else "شام"; "ar" -> if (h < 12) "ص" else "م"; else -> if (h < 12) "am" else "pm" })
        return Tr.num(s)
    }
}

/** which phone volume the sounds follow (the user's choice: media, ring or alarm volume) */
object Audio {
    fun usage(pr: Prefs) = when (pr.volStream) { "ring" -> AudioAttributes.USAGE_NOTIFICATION_RINGTONE; "alarm" -> AudioAttributes.USAGE_ALARM; else -> AudioAttributes.USAGE_MEDIA }
    fun stream(pr: Prefs) = when (pr.volStream) { "ring" -> AudioManager.STREAM_RING; "alarm" -> AudioManager.STREAM_ALARM; else -> AudioManager.STREAM_MUSIC }
    /** `alarm`: the suhoor alarm, or the adhan wanted on a silent phone — at the alarm volume */
    fun attrs(ctx: Context, alarm: Boolean = false): AudioAttributes = AudioAttributes.Builder()
        .setUsage(if (alarm) AudioAttributes.USAGE_ALARM else usage(Prefs(ctx))).setContentType(AudioAttributes.CONTENT_TYPE_MUSIC).build()
    /** a phone call is going on (or ringing): no sound of the app at all */
    fun inCall(ctx: Context) = ctx.getSystemService(AudioManager::class.java).mode.let { it == AudioManager.MODE_IN_CALL || it == AudioManager.MODE_IN_COMMUNICATION || it == AudioManager.MODE_RINGTONE }
    fun silentNow(ctx: Context) = ctx.getSystemService(AudioManager::class.java).ringerMode != AudioManager.RINGER_MODE_NORMAL
}

/** a sound heard in the app before choosing it (at the volume the adhan will have) */
object Preview {
    private var mp: MediaPlayer? = null
    var playing: Snd? = null; private set
    fun play(ctx: Context, s: Snd, fajr: Boolean = false, done: () -> Unit = {}) {
        stop()
        if (Audio.inCall(ctx)) return
        val u = SoundService.uri(ctx, s, fajr) ?: return
        playing = s
        mp = runCatching {
            MediaPlayer().apply {
                setAudioAttributes(Audio.attrs(ctx)); setDataSource(ctx, u)
                setOnCompletionListener { stop(); done() }
                prepare(); start()
            }
        }.getOrNull()
    }
    fun playUri(ctx: Context, u: Uri) {
        stop()
        mp = runCatching { MediaPlayer().apply { setAudioAttributes(Audio.attrs(ctx)); setDataSource(ctx, u); setOnCompletionListener { stop() }; prepare(); start() } }.getOrNull()
    }
    fun stop() { runCatching { mp?.stop() }; mp?.release(); mp = null; playing = null }
    fun position(): Int = runCatching { mp?.currentPosition ?: 0 }.getOrDefault(0)
    fun duration(): Int = runCatching { mp?.duration ?: 0 }.getOrDefault(0)
    fun isRunning(): Boolean = runCatching { mp?.isPlaying == true }.getOrDefault(false)
    fun pause() { runCatching { mp?.pause() } }
    fun resume() { runCatching { mp?.start() } }
    fun seekTo(ms: Int) { runCatching { mp?.seekTo(ms.coerceIn(0, duration())) } }
    fun skip(ms: Int) = seekTo(position() + ms)
}

/** the phone on vibrate at prayer time, back to ringing afterwards (only if the app put it on vibrate) */
object Vibrate {
    private const val LOGGING = false
    /** the last things the app did to the phone's sound mode, newest last (shown on the vibration page, so a wrong result can be traced) */
    fun log(pr: Prefs, what: String) {
        if (!LOGGING) return
        val t = java.time.LocalDateTime.now().format(java.time.format.DateTimeFormatter.ofPattern("dd HH:mm:ss"))
        val old = (pr.sp.getString("vibLog", "") ?: "").split("\n").filter { it.isNotBlank() }.takeLast(39)
        pr.sp.edit().putString("vibLog", (old + "$t  $what").joinToString("\n")).apply()
    }
    private fun mode(am: AudioManager) = when (am.ringerMode) { AudioManager.RINGER_MODE_NORMAL -> "ring"; AudioManager.RINGER_MODE_VIBRATE -> "vibrate"; else -> "silent" }
    private fun hm(ms: Long) = java.time.Instant.ofEpochMilli(ms).atZone(ZoneId.systemDefault()).format(java.time.format.DateTimeFormatter.ofPattern("HH:mm"))

    /** only a phone that is ringing is put on vibrate (a phone already on vibrate or silent is never touched); the end of the window is remembered */
    fun on(ctx: Context, pr: Prefs, untilMs: Long) {
        val am = ctx.getSystemService(AudioManager::class.java)
        if (System.currentTimeMillis() >= untilMs) { log(pr, "ON skipped: window already over (until ${hm(untilMs)}), phone ${mode(am)}"); return }
        if (am.ringerMode != AudioManager.RINGER_MODE_NORMAL) {
            if (pr.sp.getBoolean("vibByApp", false)) pr.sp.edit().putLong("vibUntil", untilMs).apply()
            log(pr, "ON skipped: phone already ${mode(am)} (by app: ${pr.sp.getBoolean("vibByApp", false)}), until ${hm(untilMs)}")
            return
        }
        try { am.ringerMode = AudioManager.RINGER_MODE_VIBRATE; pr.sp.edit().putBoolean("vibByApp", true).putLong("vibUntil", untilMs).apply(); log(pr, "ON: vibrate until ${hm(untilMs)}, now ${mode(am)}") }
        catch (e: SecurityException) { log(pr, "ON failed: no Do Not Disturb permission") }
    }
    /** back to ringing, only if the app itself put the phone on vibrate and it is still on vibrate (a change made by hand is left alone) */
    fun off(ctx: Context, pr: Prefs) {
        val am = ctx.getSystemService(AudioManager::class.java)
        if (!pr.sp.getBoolean("vibByApp", false)) { log(pr, "OFF ignored: the app did not put the phone on vibrate, phone ${mode(am)}"); return }
        try {
            if (am.ringerMode == AudioManager.RINGER_MODE_VIBRATE) am.ringerMode = AudioManager.RINGER_MODE_NORMAL
            log(pr, "OFF: phone now ${mode(am)}")
        } catch (e: SecurityException) { log(pr, "OFF failed: no Do Not Disturb permission (will try again when the app wakes)"); return }
        pr.sp.edit().putBoolean("vibByApp", false).apply()
    }
    /** called whenever the app wakes (alarm, opening, restart): a window that has ended must not leave the phone on vibrate */
    fun ensure(ctx: Context) {
        val pr = Prefs(ctx)
        if (pr.sp.getBoolean("vibByApp", false) && System.currentTimeMillis() >= pr.sp.getLong("vibUntil", 0L)) { log(pr, "late check: window over, restoring"); off(ctx, pr) }
    }
    fun allowed(ctx: Context) = ctx.getSystemService(NotificationManager::class.java).isNotificationPolicyAccessGranted
}

class AlarmReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, i: Intent) {
        val r = goAsync()
        Thread { try { Alarms.fire(ctx) } finally { r.finish() } }.start()
    }
}

/** after a restart, a change of time or time zone, or an app update: set the alarm again */
class BootReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, i: Intent) {
        Prefs(ctx).sp.edit().putLong("lastDone", System.currentTimeMillis()).apply()
        Vibrate.ensure(ctx); Alarms.channels(ctx); Alarms.schedule(ctx); Durood.start(ctx)
    }
}

class ActionReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, i: Intent) {
        when (i.action) {
            "BEED_YES", "BEED_NO" -> {
                Prefs(ctx).setBeed(i.getStringExtra("key") ?: return, i.action == "BEED_YES")
                ctx.getSystemService(NotificationManager::class.java).cancel(4002)
                Alarms.schedule(ctx)
            }
            "STOP" -> ctx.stopService(Intent(ctx, SoundService::class.java))
        }
    }
}

/** plays the adhan / alarm / birds with a notification that has a stop button */
class SoundService : Service() {
    private var mp: MediaPlayer? = null
    private var until = 0L
    private var session: android.media.session.MediaSession? = null
    private var screenRx: BroadcastReceiver? = null
    private var startedAt = 0L

    companion object {
        /** true while an adhan / alarm sound is playing (the app then shows a stop button) */
        var playing by androidx.compose.runtime.mutableStateOf(false)
        fun stop(ctx: Context) { ctx.stopService(Intent(ctx, SoundService::class.java)) }
        fun start(ctx: Context, s: Snd, title: String, body: String, alarm: Boolean, fajr: Boolean = false) {
            if (Audio.inCall(ctx)) return      // during a phone call nothing of the app is heard
            val i = Intent(ctx, SoundService::class.java).putExtra("snd", s.name).putExtra("title", title).putExtra("body", body).putExtra("alarm", alarm).putExtra("fajr", fajr)
            ctx.startForegroundService(i)
        }

        /** the app's own file for a sound (its Fajr version for Fajr), 0 when the app does not have it */
        fun rawId(ctx: Context, s: Snd, fajr: Boolean = false): Int {
            val r = s.raw ?: return 0
            if (fajr) ctx.resources.getIdentifier(r + "_fajr", "raw", ctx.packageName).let { if (it != 0) return it }
            return ctx.resources.getIdentifier(r, "raw", ctx.packageName)
        }

        /** the sounds that can be chosen here (only those whose recording is in the app; no phone ringtones or bells):
         *  the five prayers — adhans only; nafl times — iqamah, calls and birds; reminders / alarms — calls and birds */
        /** an adhan that has a recording of its own for Fajr («الصلاة خير من النوم») */
        fun hasFajr(ctx: Context, s: Snd) = s.adhan && s.raw != null && (s.fajrOnly || ctx.resources.getIdentifier(s.raw + "_fajr", "raw", ctx.packageName) != 0)

        fun choices(ctx: Context, use: SndUse, fajr: Boolean = false, tahajjud: Boolean = false): List<Snd> {
            val ok = Snd.entries.filter { it != Snd.DUA_HILAL && it != Snd.DUROOD_JUMUAH && it.raw != null && (fajr || !it.fajrOnly) && rawId(ctx, it, fajr) != 0 }
            val l = when (use) {
                // Fajr: only the Fajr adhans; the other prayers: none of them
                SndUse.PRAYER -> if (fajr) ok.filter { hasFajr(ctx, it) } else ok.filter { it.adhan }
                // Tahajjud: the Fajr adhans too, with the calls and the birds
                SndUse.NAFL -> if (tahajjud) ok.filter { !it.adhan || hasFajr(ctx, it) } else ok.filter { !it.adhan }
                SndUse.REMINDER -> ok.filter { !it.adhan && it.phrase != "iqama" } + Snd.NOTIFY
            }
            val order = listOf("makkah", "madinah", "other", "birds", "phone")
            return l.sortedBy { order.indexOf(it.city) * 10 + (if (it.adhan) 0 else if (it.short) 1 else 2) }
        }

        /** the sound file of the app, or null when that sound is not (yet) in the app */
        fun uri(ctx: Context, s: Snd, fajr: Boolean = false): Uri? {
            val id = rawId(ctx, s, fajr)
            // no phone ringtone: a missing recording falls back to «حي على الصلاة»
            return when {
                id != 0 -> Uri.parse("android.resource://${ctx.packageName}/$id")
                s == Snd.SILENT || s == Snd.NOTIFY -> null
                else -> rawId(ctx, Snd.SHORT_HAYYA).takeIf { it != 0 }?.let { Uri.parse("android.resource://${ctx.packageName}/$it") }
            }
        }
    }

    override fun onBind(i: Intent?): IBinder? = null

    override fun onStartCommand(i: Intent?, flags: Int, startId: Int): Int {
        if (i == null) { stopSelf(); return START_NOT_STICKY }
        Tr.lang = Prefs(this).lang.ifEmpty { "en" }
        val alarm = i.getBooleanExtra("alarm", false)
        val stop = PendingIntent.getBroadcast(this, 20, Intent(this, ActionReceiver::class.java).setAction("STOP"), PendingIntent.FLAG_IMMUTABLE)
        val open = PendingIntent.getActivity(this, 21, Intent(this, MainActivity::class.java).putExtra("tab", 0).putExtra("overLock", true), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val n = Notification.Builder(this, if (alarm) Alarms.CH_ALARM else Alarms.CH_ADHAN).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(this))
            .setContentTitle(i.getStringExtra("title")).setContentText(i.getStringExtra("body"))
            .setContentIntent(if (alarm) open else stop).setOngoing(true).setDeleteIntent(stop)
            .apply { if (Build.VERSION.SDK_INT >= 31) setForegroundServiceBehavior(Notification.FOREGROUND_SERVICE_IMMEDIATE) }
            .addAction(Notification.Action.Builder(null, Tr["stop"], stop).build())
            .apply { if (alarm) setFullScreenIntent(open, true).setCategory(Notification.CATEGORY_ALARM) }
            .build()
        if (Build.VERSION.SDK_INT >= 29) startForeground(77, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK) else startForeground(77, n)
        val s = runCatching { Snd.valueOf(i.getStringExtra("snd") ?: "") }.getOrDefault(Snd.TONE)
        play(s, alarm, i.getBooleanExtra("fajr", false))
        return START_NOT_STICKY
    }

    private fun play(s: Snd, alarm: Boolean, fajr: Boolean) {
        mp?.release(); mp = null
        val u = uri(this, s, fajr) ?: run { stopSelf(); return }
        // the suhoor alarm repeats for up to 3 minutes; the phone's own tone at most 40 seconds; an adhan plays once
        val own = rawId(this, s, fajr)
        until = System.currentTimeMillis() + when { alarm -> 180_000L; own == 0 -> 40_000L; else -> 600_000L }
        try {
            mp = MediaPlayer().apply {
                setAudioAttributes(Audio.attrs(this@SoundService, alarm || Audio.silentNow(this@SoundService)))
                setDataSource(this@SoundService, u)
                isLooping = alarm || own == 0
                setOnCompletionListener { stopSelf() }
                setOnErrorListener { _, _, _ -> stopSelf(); true }
                prepare(); start(); SoundService.playing = true
            }
            Thread { while (mp != null && System.currentTimeMillis() < until) Thread.sleep(500); if (mp != null) stopSelf() }.start()
            startedAt = System.currentTimeMillis()
            runCatching { volumeKeys(alarm || Audio.silentNow(this)) }
            // a press of the power button (the screen goes off, or comes on) stops an adhan; not the suhoor alarm
            if (!alarm) runCatching { watchPower() }
        } catch (e: Exception) { stopSelf() }
    }

    /** the volume buttons raise / lower the adhan also when the screen is off or the phone is locked:
     *  a media session that is «playing» receives the volume keys; they move the volume of the stream the adhan plays on */
    private fun volumeKeys(alarmStream: Boolean) {
        val am = getSystemService(AudioManager::class.java)
        val stream = if (alarmStream) AudioManager.STREAM_ALARM else Audio.stream(Prefs(this))
        val max = am.getStreamMaxVolume(stream)
        val vp = object : android.media.VolumeProvider(android.media.VolumeProvider.VOLUME_CONTROL_ABSOLUTE, max, am.getStreamVolume(stream)) {
            override fun onAdjustVolume(direction: Int) {
                runCatching { am.adjustStreamVolume(stream, if (direction > 0) AudioManager.ADJUST_RAISE else AudioManager.ADJUST_LOWER, 0) }
                currentVolume = am.getStreamVolume(stream)
            }
            override fun onSetVolumeTo(v: Int) {
                runCatching { am.setStreamVolume(stream, v.coerceIn(0, max), 0) }
                currentVolume = am.getStreamVolume(stream)
            }
        }
        session = android.media.session.MediaSession(this, "adhan").apply {
            setPlaybackToRemote(vp)
            setPlaybackState(android.media.session.PlaybackState.Builder().setActions(0)
                .setState(android.media.session.PlaybackState.STATE_PLAYING, 0L, 1f).build())
            isActive = true
        }
    }

    private fun watchPower() {
        screenRx = object : BroadcastReceiver() {
            override fun onReceive(c: Context, i: Intent) {
                // the first seconds are the adhan's own notification lighting the screen
                if (System.currentTimeMillis() - startedAt > 4000) stopSelf()
            }
        }
        registerReceiver(screenRx, IntentFilter().apply { addAction(Intent.ACTION_SCREEN_OFF); addAction(Intent.ACTION_SCREEN_ON) })
    }

    override fun onDestroy() {
        mp?.release(); mp = null; playing = false
        runCatching { screenRx?.let { unregisterReceiver(it) } }; screenRx = null
        runCatching { session?.isActive = false; session?.release() }; session = null
        super.onDestroy()
    }
}

/** the du'a of the new moon */
object Hilal {
    const val HOURS = 4
    /** the Arabic, then the translation (none in the Arabic screens) */
    fun text() = Tr["hilalAr"] + if (Tr.lang == "ar") "" else "\n" + Tr["hilalTr"]
    /** from 30 minutes after Maghrib on the first night of a hijri month, for some hours */
    fun active(pr: Prefs, place: Place, now: ZonedDateTime): Boolean {
        if (!pr.hilalDua) return false
        val d = now.toLocalDate()
        if (Schedule.hijriOf(pr, d.plusDays(1)).day != 1) return false
        val mg = Schedule.day(pr, place, d)[P.MAGHRIB]
        return !now.isBefore(mg.plusMinutes(30)) && now.isBefore(mg.plusHours(HOURS.toLong()))
    }
}
