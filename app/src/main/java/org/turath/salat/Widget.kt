package org.turath.salat

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.graphics.Color
import android.os.SystemClock
import android.widget.RemoteViews
import java.time.LocalDate
import java.time.ZonedDateTime
import java.time.chrono.HijrahDate
import java.time.format.TextStyle
import java.util.Locale

/** the prayer widget (4×2): city and date, the current / next prayer with a live count, the six times */
class Widget : AppWidgetProvider() {
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) = update(ctx)

    companion object {
        private val IDS = intArrayOf(R.id.w0, R.id.w1, R.id.w2, R.id.w3, R.id.w4, R.id.w5)
        private val NAMES = intArrayOf(R.id.n0, R.id.n1, R.id.n2, R.id.n3, R.id.n4, R.id.n5)
        private val COLS = intArrayOf(R.id.c0, R.id.c1, R.id.c2, R.id.c3, R.id.c4, R.id.c5)
        private val SIX = listOf(P.FAJR, P.SUNRISE, P.DHUHR, P.ASR, P.MAGHRIB, P.ISHA)
        const val GOLD = 0xFF26C6DA.toInt()

        /** all the app's widgets */
        fun update(ctx: Context) {
            guard(ctx, Widget::class.java, R.layout.widget, R.id.city) { prayer(ctx, Widget::class.java, R.layout.widget, true) }
            guard(ctx, WidgetSmall::class.java, R.layout.widget_small, R.id.city) { prayer(ctx, WidgetSmall::class.java, R.layout.widget_small, false) }
            guard(ctx, WidgetCal::class.java, R.layout.widget_cal, R.id.month) { WidgetCal.draw(ctx) }
            runCatching { nextNote(ctx) }
        }

        /** runs one widget's drawing; when it fails the widget shows what failed (the kind of error and where) instead of staying empty without a word */
        fun guard(ctx: Context, cls: Class<*>, layout: Int, textId: Int, draw: () -> Unit) {
            val err = runCatching { draw() }.exceptionOrNull() ?: return
            android.util.Log.e("SalatWidget", "drawing failed", err)
            runCatching {
                val mgr = AppWidgetManager.getInstance(ctx)
                val ids = mgr.getAppWidgetIds(ComponentName(ctx, cls)); if (ids.isEmpty()) return
                val v = RemoteViews(ctx.packageName, layout)
                val at = err.stackTrace.firstOrNull { it.className.startsWith("org.turath") }?.let { it.fileName + ":" + it.lineNumber } ?: ""
                v.setTextViewText(textId, "⚠ " + err.javaClass.simpleName + " " + at)
                mgr.updateAppWidget(ids, v)
            }
        }

        fun settingsIntent(ctx: Context, code: Int): PendingIntent = PendingIntent.getActivity(ctx, code, Intent(ctx, WidgetSettings::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)

        /** the moving line under the times: the nafl times, the adhkar, Friday's salawat, today's special day */
        fun ticker(pr: Prefs, place: Place, now: ZonedDateTime, t: DayTimes): String {
            // sunrise until Ishraq, and the zawal time before Dhuhr: only the «Prohibited Time» message moves
            t.forbiddenAt(now)?.let { f -> if (f.first == t[P.SUNRISE] || f.first == t[P.ZAWAL]) return (Tr["prohibited"] + "     ◆     ").repeat(3).trim() }
            val l = mutableListOf<String>()
            if (Hilal.active(pr, place, now)) l += "🌙 " + Tr["hilalTitle"] + ": " + Hilal.text().replace("\n", "     ")
            val h = Schedule.hijriNow(pr, place, now)
            // the two Eids: the greeting first, in the language of the app
            if ((h.month == 10 && h.day == 1) || (h.month == 12 && h.day == 10)) l += Tr["eidMsg"]
            org.turath.salat.ui.specialsOf(h.month, h.day).forEach { l += "★ " + Tr.num(h.day) + " " + Tr.hijriMonth(h.month) + " — " + it }
            for (e in pr.events) if (e.on && e.on(now.toLocalDate(), h)) l += "• " + e.label.ifEmpty { Tr["event"] }
            // the salawat reminder runs from Thursday's Maghrib to Friday's Maghrib
            val jumuahDays = (now.dayOfWeek == java.time.DayOfWeek.THURSDAY && !now.isBefore(t[P.MAGHRIB])) || (now.dayOfWeek == java.time.DayOfWeek.FRIDAY && now.isBefore(t[P.MAGHRIB]))
            if (jumuahDays) l += Tr["tkFriday"]
            listOf(P.TAHAJJUD, P.ISHRAQ, P.CHASHT).forEach { l += Tr.p(it).substringBefore(" (") + " " + Alarms.fmt(pr, t[it]) }
            l += if (now.isBefore(t[P.DHUHR])) Tr["azkarM"] + ": " + Tr["tkAzkarM"] else Tr["azkarE"] + ": " + Tr["tkAzkarE"]
            return l.joinToString("     ◆     ")
        }

        /** the always-there notification: the next prayer with a live count (when the user wants it) */
        fun nextNote(ctx: Context) {
            val nm = ctx.getSystemService(android.app.NotificationManager::class.java)
            val pr = Prefs(ctx); val place = pr.place
            if (!pr.persistent || place == null) { nm.cancel(4100); return }
            Tr.lang = pr.lang.ifEmpty { "en" }
            val now = ZonedDateTime.now(Schedule.zone(place))
            val st = Schedule.state(pr, place, now)
            val t = Schedule.day(pr, place, now.toLocalDate())
            val line = listOf(P.FAJR, P.SUNRISE, P.DHUHR, P.ASR, P.MAGHRIB, P.ISHA).joinToString("  ") { Tr.pf(it, t.date).substringBefore(" (") + " " + Alarms.fmt(pr, t[it]).substringBefore(" ") }
            val n = android.app.Notification.Builder(ctx, Alarms.CH_NEXT).setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(ctx))
                .setContentTitle(pname(st.next, now) + " — " + Alarms.fmt(pr, st.nextAt)).setContentText(line)
                .setWhen(st.nextAt.toInstant().toEpochMilli()).setShowWhen(true).setUsesChronometer(true).setChronometerCountDown(true)
                .setOngoing(true).setOnlyAlertOnce(true)
                .setContentIntent(PendingIntent.getActivity(ctx, 6, Intent(ctx, MainActivity::class.java).putExtra("tab", 0), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)).build()
            nm.notify(4100, n)
        }

        fun ink(pr: Prefs) = if (pr.widgetInk >= 0) Pal.ink(pr.widgetInk) else if (pr.widgetLight) Color.parseColor("#1B1B1B") else Color.WHITE
        fun dim(pr: Prefs) = if (pr.widgetInk >= 0) (Pal.ink(pr.widgetInk) and 0x00FFFFFF) or 0xCC000000.toInt()
            else if (pr.widgetLight) Color.parseColor("#99000000") else Color.parseColor("#CCFFFFFF")
        fun accent(pr: Prefs) = Pal.COLORS[pr.widgetAccent]
        /** the time of the city: amber, a colour of its own (the day is in the text colour, the city and weather in the main colour) */
        fun clockColor(pr: Prefs) = if (pr.widgetLight) Color.parseColor("#B26A00") else Color.parseColor("#FFC857")
        /** the moving line: clearly readable on the background (bright amber on dark, deep amber on light) unless the user chose a colour */
        fun tickerColor(pr: Prefs) = if (pr.widgetTicker >= 0) Pal.ink(pr.widgetTicker) else if (pr.widgetLight) Color.parseColor("#00838F") else Color.parseColor("#26C6DA")
        /** the prayer's name; on Fridays Dhuhr is shown as Jumu'ah */
        fun pname(p: P, now: ZonedDateTime) = if (p == P.DHUHR && now.dayOfWeek == java.time.DayOfWeek.FRIDAY) Tr["JUMUAH"] else Tr.p(p).substringBefore(" (")
        /** the moving line under the times (a marquee, as before). Urdu and Arabic text starts with a right-to-left mark so that it moves in its own direction */
        fun setTicker(v: RemoteViews, text: String, pr: Prefs) {
            v.setTextViewText(R.id.ticker, (if (Tr.rtl) "\u200F" else "") + text)
            v.setTextColor(R.id.ticker, tickerColor(pr)); size(v, R.id.ticker, 13f, pr)
        }

        private fun size(v: RemoteViews, id: Int, sp: Float, pr: Prefs) = v.setTextViewTextSize(id, android.util.TypedValue.COMPLEX_UNIT_SP, sp * pr.widgetSize / 100f)

        /** the background with the chosen transparency, light or dark */
        fun background(v: RemoteViews, pr: Prefs) {
            // a ready-made background for each step of 5 %: 0 = solid, 100 = clear (the same on every launcher)
            v.setImageViewResource(R.id.bg, WidgetBg.res(pr.widgetLight, pr.widgetAlpha)); v.setInt(R.id.bg, "setImageAlpha", 255)
        }

        /** no city chosen yet: the widget says so (and opens the app) instead of staying empty */
        fun needCity(ctx: Context, mgr: AppWidgetManager, ids: IntArray, layout: Int, textId: Int) {
            val pr = Prefs(ctx); Tr.lang = pr.lang.ifEmpty { "en" }
            val v = RemoteViews(ctx.packageName, layout)
            background(v, pr)
            v.setTextViewText(textId, Tr["needCity"]); v.setTextColor(textId, ink(pr))
            v.setOnClickPendingIntent(R.id.root, PendingIntent.getActivity(ctx, 48, Intent(ctx, MainActivity::class.java), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
            runCatching { mgr.updateAppWidget(ids, v) }
        }

        private fun prayer(ctx: Context, cls: Class<*>, layout: Int, full: Boolean) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, cls))
            if (ids.isEmpty()) return
            val pr = Prefs(ctx); val place = pr.place ?: run { needCity(ctx, mgr, ids, layout, R.id.city); return }
            Tr.lang = pr.lang.ifEmpty { "en" }
            val now = ZonedDateTime.now(Schedule.zone(place))
            val t = Schedule.day(pr, place, now.toLocalDate())
            val st = Schedule.state(pr, place, now)
            val v = RemoteViews(ctx.packageName, layout)
            background(v, pr)
            val ink = ink(pr); val dim = dim(pr)
            val wx = Weather.text(pr) ?: ""
            // the full widget: the weather stands between the prayer and its count; the small one has it beside the city
            v.setTextViewText(R.id.city, if (full) place.name else place.name + (if (wx.isEmpty()) "" else "  $wx"))
            if (full) { v.setTextViewText(R.id.wx, wx); v.setTextColor(R.id.wx, accent(pr)); size(v, R.id.wx, 16f, pr) }
            v.setTextColor(R.id.city, accent(pr))
            v.setTextColor(R.id.prayer, ink); v.setTextColor(R.id.count, ink)
            size(v, R.id.city, 12f, pr); size(v, R.id.prayer, if (full) 24f else 30f, pr); size(v, R.id.count, if (full) 22f else 28f, pr)
            // within 30 minutes of a prayer's time: count up from it; otherwise: count down to the next
            val upFrom = st.currentAt?.takeIf { st.current != P.SUNRISE && now.isBefore(it.plusMinutes(30)) }
            val base = SystemClock.elapsedRealtime() - System.currentTimeMillis()
            val shown = if (upFrom != null) st.current!! else st.next
            v.setTextViewText(R.id.prayer, pname(shown, now))
            // the zawal time (no prayer): «Prohibited Time» in red
            if (t.forbiddenAt(now)?.first == t[P.ZAWAL]) {
                v.setTextViewText(R.id.prayer, Tr["prohibited"]); v.setTextColor(R.id.prayer, 0xFFFF3B30.toInt()); size(v, R.id.prayer, if (full) 17f else 21f, pr)
            }
            if (upFrom != null) {
                v.setChronometer(R.id.count, base + upFrom.toInstant().toEpochMilli(), "+%s", true)
                v.setChronometerCountDown(R.id.count, false)
            } else {
                v.setChronometer(R.id.count, base + st.nextAt.toInstant().toEpochMilli(), "−%s", true)
                v.setChronometerCountDown(R.id.count, true)
            }
            if (full) {
                // from sunrise until its time is over (the end of the forbidden time, Ishraq) the border stays on Sunrise; then it goes to Dhuhr / Jumu'ah
                val hl = if (t.forbiddenAt(now)?.first == t[P.SUNRISE]) P.SUNRISE else shown
                SIX.forEachIndexed { i, p ->
                    val on = p == hl
                    v.setTextViewText(NAMES[i], pname(p, now))
                    v.setTextViewText(IDS[i], Alarms.fmt(pr, t[p]).replace(" صبح", "").replace(" شام", "").replace(" am", "").replace(" pm", ""))
                    v.setTextColor(NAMES[i], if (on) accent(pr) else dim)
                    v.setTextColor(IDS[i], if (on) accent(pr) else ink)
                    // the current prayer: a border in the chosen colour (no filled highlight)
                    v.setInt(COLS[i], "setBackgroundResource", if (on) Pal.BORDERS[pr.widgetAccent] else R.drawable.wcal_none)
                    size(v, NAMES[i], 12f, pr); size(v, IDS[i], 14f, pr)
                }
                val h = Schedule.hijriNow(pr, place, now)
                val loc = Locale(Tr.lang)
                v.setTextViewText(R.id.date, now.dayOfWeek.getDisplayName(TextStyle.FULL, loc))
                v.setTextViewText(R.id.date2, Tr.hijri(h) + "   ·   " + org.turath.salat.ui.DateFmt.greg(ctx, pr, now.toLocalDate()))
                v.setTextColor(R.id.date, ink); v.setTextColor(R.id.date2, dim)
                // the local time of the city, between the day and the countdown
                v.setString(R.id.clock, "setTimeZone", place.tz)
                v.setCharSequence(R.id.clock, "setFormat12Hour", if (pr.h24) "HH:mm" else "h:mm a")
                v.setCharSequence(R.id.clock, "setFormat24Hour", "HH:mm")
                v.setTextColor(R.id.clock, clockColor(pr)); size(v, R.id.clock, 14f, pr)
                size(v, R.id.date, 15f, pr); size(v, R.id.date2, 11f, pr)
            }
            v.setOnClickPendingIntent(R.id.root, PendingIntent.getActivity(ctx, 5, Intent(ctx, MainActivity::class.java).putExtra("tab", 0), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
            if (full) {
                // sunrise until Ishraq and the zawal time: the Sunrise cell and the message are red and blink, the moving line stops
                val fbStart = t.forbiddenAt(now)?.first
                val sunriseF = fbStart != null && fbStart == t[P.SUNRISE]
                // 15 minutes before sunrise and before sunset: the moving line stops and «Sunrise ↑» / «Sunset ↓» counts down
                val soonRise = !now.isBefore(t[P.SUNRISE].minusMinutes(15)) && now.isBefore(t[P.SUNRISE])
                // on a fasting day the countdown to sunset and the reminder of the iftar du'a are one (it starts when the iftar reminder does)
                val fasting = pr.fastDay(now.toLocalDate())
                val soonSet = !now.isBefore(t[P.MAGHRIB].minusMinutes(if (fasting) pr.iftarBefore.toLong() else 15)) && now.isBefore(t[P.MAGHRIB])
                val soon = soonRise || soonSet
                val fb = sunriseF || (fbStart != null && fbStart == t[P.ZAWAL]) || soon
                v.setViewVisibility(R.id.blink1, if (sunriseF) android.view.View.VISIBLE else android.view.View.GONE)
                if (sunriseF) { v.setTextColor(NAMES[1], 0xFFFF3B30.toInt()); v.setTextColor(IDS[1], 0xFFFF3B30.toInt()) }
                v.setViewVisibility(R.id.tbl, if (fb) android.view.View.VISIBLE else android.view.View.GONE)
                if (fb) {
                    val end = when { soonRise -> t[P.SUNRISE]; soonSet -> t[P.MAGHRIB]; else -> t.forbiddenAt(now)!!.second }
                    val msg = when { soonRise -> Tr["sunriseT"] + " ↑"; soonSet -> Tr["sunsetT"] + (if (fasting) " · " + Tr["iftarShort"] else "") + " ↓"; else -> "⛔ " + Tr["prohibitedEnd"] + " - " + Alarms.fmt(pr, end) }
                    val b = SystemClock.elapsedRealtime() - System.currentTimeMillis()
                    for ((tv, ch) in listOf(R.id.tb0 to R.id.tc0, R.id.tb1 to R.id.tc1)) {
                        v.setTextViewText(tv, msg)
                        v.setChronometer(ch, b + end.toInstant().toEpochMilli(), "−%s", true)
                        v.setChronometerCountDown(ch, true)
                        // the message never blinks: steady in the widget colour before sunrise / sunset, steady red in the prohibited time
                        // (the Sunrise cell above is what blinks)
                        val mc = if (soon) accent(pr) else 0xFFFF3B30.toInt()
                        v.setTextColor(tv, mc); v.setTextColor(ch, mc)
                    }
                }
                v.setOnClickPendingIntent(R.id.gear, settingsIntent(ctx, 46))
                setTicker(v, ticker(pr, place, now, t), pr)
                // in the forbidden time the red message lies over the line; the line itself stays in place (hiding it would stop it) but is made clear
                // (the line is never hidden: a marquee that was hidden does not start moving again; it is only made clear, so it keeps moving all the time)
                v.setViewVisibility(R.id.ticker, android.view.View.VISIBLE)
                if (fb) v.setTextColor(R.id.ticker, 0x00000000)
            }
            mgr.updateAppWidget(ids, v)
        }
    }
}

/** the small prayer widget (4×1): the prayer and its count */
class WidgetSmall : AppWidgetProvider() {
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) = Widget.update(ctx)
}

/** the hijri calendar widget: a month with its gregorian dates; ‹ › change the month, the title goes back to this month */
class WidgetCal : AppWidgetProvider() {
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) = draw(ctx)

    override fun onReceive(ctx: Context, i: Intent) {
        val pr = Prefs(ctx)
        when (i.action) {
            "org.turath.salat.CAL_PREV" -> { pr.sp.edit().putInt("wcalOff", pr.sp.getInt("wcalOff", 0) - 1).apply(); draw(ctx) }
            "org.turath.salat.CAL_NEXT" -> { pr.sp.edit().putInt("wcalOff", pr.sp.getInt("wcalOff", 0) + 1).apply(); draw(ctx) }
            "org.turath.salat.CAL_TODAY" -> { pr.sp.edit().putInt("wcalOff", 0).apply(); draw(ctx) }
            else -> super.onReceive(ctx, i)
        }
    }

    companion object {
        private val ROWS = intArrayOf(R.id.r0, R.id.r1, R.id.r2, R.id.r3, R.id.r4, R.id.r5)
        private val HEADS = intArrayOf(R.id.d0, R.id.d1, R.id.d2, R.id.d3, R.id.d4, R.id.d5, R.id.d6)

        private fun act(ctx: Context, a: String, code: Int) = PendingIntent.getBroadcast(ctx, code,
            Intent(ctx, WidgetCal::class.java).setAction(a), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)

        fun draw(ctx: Context) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, WidgetCal::class.java))
            if (ids.isEmpty()) return
            val pr = Prefs(ctx)
            val calIds = AppWidgetManager.getInstance(ctx).getAppWidgetIds(ComponentName(ctx, WidgetCal::class.java))
            val place = pr.place ?: run { if (calIds.isNotEmpty()) Widget.needCity(ctx, AppWidgetManager.getInstance(ctx), calIds, R.layout.widget_cal, R.id.month); return }
            Tr.lang = pr.lang.ifEmpty { "en" }
            // the calendar's «today» is the phone's date (the prayer widget's Hijri date alone changes at Maghrib)
            val nowH = Schedule.hijriOf(pr, LocalDate.now())
            var ym = nowH.year * 12 + nowH.month - 1 + pr.sp.getInt("wcalOff", 0)
            val y = ym / 12; val m = ym % 12 + 1
            val len = runCatching { HijrahDate.of(y, m, 1).lengthOfMonth() }.getOrDefault(30)
            val first: LocalDate = runCatching { LocalDate.from(HijrahDate.of(y, m, 1)).minusDays(pr.hijriAdjust.toLong()) }.getOrNull() ?: return
            val ws = pr.weekStart
            val lead = (first.dayOfWeek.value - ws + 7) % 7
            val v = RemoteViews(ctx.packageName, R.layout.widget_cal)
            Widget.background(v, pr)
            val ink = Widget.ink(pr); val dim = Widget.dim(pr)
            val loc = Locale(Tr.lang)
            val last = first.plusDays((len - 1).toLong())
            v.setTextViewText(R.id.month, Tr.hijriMonth(m) + " " + Tr.num(y))
            v.setTextViewText(R.id.gmonth, Tr.num(first.month.getDisplayName(TextStyle.FULL, loc) +
                (if (last.month != first.month) " – " + last.month.getDisplayName(TextStyle.FULL, loc) else "") + " " + last.year))
            v.setTextColor(R.id.month, ink); v.setTextColor(R.id.gmonth, dim); v.setTextColor(R.id.prev, ink); v.setTextColor(R.id.next, ink)
            // short day names (the first letters of the full name)
            for (i in 0 until 7) {
                val d = (ws - 1 + i) % 7 + 1
                v.setTextViewText(HEADS[i], Tr.dayWidget(d))
                v.setTextColor(HEADS[i], Widget.tickerColor(pr))
                if (Tr.lang != "en") v.setTextViewTextSize(HEADS[i], android.util.TypedValue.COMPLEX_UNIT_SP, 8.5f)
            }
            for (r in ROWS) v.removeAllViews(r)
            for (row in 0 until 6) for (col in 0 until 7) {
                val d = row * 7 + col - lead + 1
                val c = RemoteViews(ctx.packageName, R.layout.wcal_cell)
                if (d in 1..len) {
                    val g = first.plusDays((d - 1).toLong())
                    val today = pr.sp.getInt("wcalOff", 0) == 0 && d == nowH.day
                    val sp = special(m, d)
                    val friday = g.dayOfWeek == java.time.DayOfWeek.FRIDAY
                    // the user's own events: their colour and the first words of the first one
                    val ev = pr.events.filter { it.on && it.on(g, Hijri(y, m, d)) }
                    c.setTextViewText(R.id.h, Tr.num(d)); c.setTextViewText(R.id.g, Tr.num(g.dayOfMonth))
                    c.setTextColor(R.id.h, when { today -> Color.BLACK; friday -> Color.parseColor("#3DBE6F"); else -> ink })
                    c.setTextColor(R.id.g, if (today) Color.parseColor("#99000000") else dim)
                    if (ev.isNotEmpty()) {
                        c.setViewVisibility(R.id.e, android.view.View.VISIBLE)
                        c.setTextViewText(R.id.e, ev[0].label.ifEmpty { Tr["event"] }.take(8))
                        c.setTextColor(R.id.e, if (today) Color.BLACK else Color.WHITE)
                    }
                    // the known Islamic days filled: the Eids, Arafah, Ashura, Badr … in green, the ten days, the white days … in gold
                    val big = org.turath.salat.ui.strong(m, d)
                    val anySp = org.turath.salat.ui.specialsOf(m, d).isNotEmpty()
                    if (big && !today) c.setTextColor(R.id.h, Color.WHITE)
                    c.setInt(R.id.cell, "setBackgroundResource", when { today -> R.drawable.wcal_today; ev.isNotEmpty() -> R.drawable.wcal_event; big -> R.drawable.wcal_strong; anySp || sp -> R.drawable.wcal_special
                        friday -> R.drawable.wcal_friday; else -> R.drawable.wcal_none })
                }
                v.addView(ROWS[row], c)
            }
            // a tap on the widget itself opens the calendar (not the screen the app was left on)
            v.setOnClickPendingIntent(R.id.root, PendingIntent.getActivity(ctx, 47, Intent(ctx, MainActivity::class.java).putExtra("tab", 3), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
            v.setOnClickPendingIntent(R.id.prev, act(ctx, "org.turath.salat.CAL_PREV", 41))
            v.setOnClickPendingIntent(R.id.next, act(ctx, "org.turath.salat.CAL_NEXT", 42))
            v.setOnClickPendingIntent(R.id.title, act(ctx, "org.turath.salat.CAL_TODAY", 43))
            // ☰ opens the calendar in the app (to add an event); ⚙ the widget's look
            v.setOnClickPendingIntent(R.id.menu, PendingIntent.getActivity(ctx, 44, Intent(ctx, MainActivity::class.java).putExtra("tab", 3).addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP),
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
            v.setOnClickPendingIntent(R.id.gear, Widget.settingsIntent(ctx, 45))
            v.setTextColor(R.id.menu, ink)
            // the moving line: this month's known days and the user's events, then today's line of the prayer widget
            runCatching {
                val items = mutableListOf<String>()
                for (d in 1..len) {
                    val g = first.plusDays((d - 1).toLong())
                    org.turath.salat.ui.specialsOf(m, d).forEach { items += Tr.num(d) + " " + Tr.hijriMonth(m) + ": " + it }
                    pr.events.filter { it.on && it.on(g, Hijri(y, m, d)) }.forEach { items += Tr.num(d) + " " + Tr.hijriMonth(m) + ": " + it.label.ifEmpty { Tr["event"] } }
                }
                org.turath.salat.ui.ISLAMIC_DAYS.filter { it.m == m && it.d == null }.forEach { items += Tr.hijriMonth(m) + ": " + Tr[it.key] }
                val now = ZonedDateTime.now(Schedule.zone(place))
                items += Widget.ticker(pr, place, now, Schedule.day(pr, place, now.toLocalDate()))
                Widget.setTicker(v, items.distinct().joinToString("     ◆     "), pr)
            }
            mgr.updateAppWidget(ids, v)
        }

        /** Ramadan, the two Eids, Arafah, Ashura, the white days */
        fun special(m: Int, d: Int) = m == 9 || (m == 10 && d == 1) || (m == 12 && d in 9..10) || (m == 1 && d in 9..10) || d in 13..15
    }
}
