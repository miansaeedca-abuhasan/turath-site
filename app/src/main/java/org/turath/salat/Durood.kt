package org.turath.salat

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.ServiceInfo
import android.media.AudioManager
import android.media.MediaPlayer
import android.net.Uri
import android.os.Build
import android.os.IBinder
import org.turath.salat.ui.LocalMasjid

/**
 * Each time the phone is unlocked: a gentle reminder to send salawat on the Prophet (a recorded human voice only,
 * no computer voice): the app's recordings durood_1 … durood_10 in res/raw, and the files the user chose from the phone.
 * Not when the phone is on silent / vibrate (prayer time) or during a call; at most once every few minutes (setting).
 */
object Durood {
    /** the app's recordings durood_1 … durood_10 (the same voice), in this order */
    val PHRASES = listOf(
        "صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ",
        "صَلِّ عَلَى النَّبِيِّ",
        "اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّدٍ",
        "صَلِّ عَلَى رَسُولِ اللَّهِ",
        "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ",
        "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ عَبْدِكَ وَرَسُولِكَ",
        "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ",
        "اللَّهُمَّ صَلِّ عَلَى نَبِيِّنَا مُحَمَّدٍ",
        "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأُمِّيِّ وَعَلَى آلِهِ وَصَحْبِهِ وَسَلِّمْ",
        "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَأَزْوَاجِهِ وَذُرِّيَّتِهِ",
    )

    /** the recordings the user chose (all by default) */
    /** only «صَلِّ عَلَى النَّبِيِّ» by default; whatever else is played was ticked in the list */
    fun chosen(pr: Prefs): Set<Int> = pr.sp.getString("duroodSel2", null)?.split(',')?.mapNotNull { it.toIntOrNull() }?.toSet() ?: setOf(1)
    fun setChosen(pr: Prefs, v: Set<Int>) = pr.sp.edit().putString("duroodSel2", v.sorted().joinToString(",")).apply()
    fun rawUri(ctx: Context, i: Int): Uri? = ctx.resources.getIdentifier("durood_${i + 1}", "raw", ctx.packageName).takeIf { it != 0 }?.let { Uri.parse("android.resource://${ctx.packageName}/$it") }

    /** countries where a mosque usually holds two or more Jumu'ah prayers (a crowd too big for one hall): North America, Europe, Oceania, Japan, Singapore */
    val MULTI_JUMUAH = setOf("CA", "US", "GB", "IE", "AU", "NZ", "DE", "FR", "NL", "BE", "LU", "CH", "AT", "SE", "NO", "DK", "FI", "IS", "IT", "ES", "PT", "GR",
        "PL", "CZ", "HU", "RO", "BG", "HR", "SI", "SK", "LT", "LV", "EE", "MT", "CY", "UA", "RS", "BA", "AL", "MK", "ME", "XK", "BY", "MD", "LI", "MC", "AD", "SM")

    /** the user's choice: "auto" (by country or by the chosen masjid having two or more Jumu'ah times), "on", "off" */
    fun jumMode(pr: Prefs) = pr.sp.getString("duroodJum", "auto") ?: "auto"
    fun setJumMode(pr: Prefs, v: String) = pr.sp.edit().putString("duroodJum", v).apply()
    fun multiJumuah(pr: Prefs): Boolean = when (jumMode(pr)) {
        "on" -> true
        "off" -> false
        else -> LocalMasjid.jumuah(pr).size >= 2 || (pr.place?.country?.uppercase() in MULTI_JUMUAH)
    }

    /** on Friday: from the time of Jumu'ah (Dhuhr) until the phone goes on vibrate for Asr (or Asr itself when that is off) no salawat is played; null on other days or where there is one Jumu'ah only */
    fun pauseWindow(pr: Prefs, d: java.time.LocalDate, t: DayTimes, zone: java.time.ZoneId): Pair<java.time.ZonedDateTime, java.time.ZonedDateTime>? {
        if (d.dayOfWeek != java.time.DayOfWeek.FRIDAY || !multiJumuah(pr)) return null
        val end = if (pr.vibOn("ASR") && pr.vibLen("ASR") > 0) VibWin.start(pr, "ASR", t[P.ASR], d, zone) else t[P.ASR]
        return if (end.isAfter(t[P.DHUHR])) t[P.DHUHR] to end else null
    }
    /** is the salawat paused at this moment? */
    fun pausedAt(ctx: Context, now: java.time.ZonedDateTime): Boolean = runCatching {
        val pr = Prefs(ctx); val place = pr.place ?: return false
        val zone = Schedule.zone(place); val n = now.withZoneSameInstant(zone); val d = n.toLocalDate()
        val w = pauseWindow(pr, d, Schedule.day(pr, place, d), zone) ?: return false
        !n.isBefore(w.first) && n.isBefore(w.second)
    }.getOrDefault(false)

    fun on(pr: Prefs) = pr.sp.getBoolean("durood", true)
    fun gapMinutes(pr: Prefs) = pr.sp.getInt("duroodGap", 0)

    /** the recordings to play: the app's chosen ones, then the user's own */
    fun sources(ctx: Context): List<Uri> { val pr = Prefs(ctx)
        return chosen(pr).sorted().mapNotNull { rawUri(ctx, it) } }

    fun start(ctx: Context) {
        if (!on(Prefs(ctx)) || sources(ctx).isEmpty()) { ctx.stopService(Intent(ctx, DuroodService::class.java)); return }
        runCatching { ctx.startForegroundService(Intent(ctx, DuroodService::class.java)) }
    }
}

class DuroodService : Service() {
    private var mp: MediaPlayer? = null

    private val rx = object : BroadcastReceiver() {
        override fun onReceive(c: Context, i: Intent) {
            // unlocking, or the screen turning on when there is no lock (with a lock the unlock itself is awaited)
            val locked = c.getSystemService(android.app.KeyguardManager::class.java).isKeyguardLocked
            if (i.action == Intent.ACTION_USER_PRESENT || (i.action == Intent.ACTION_SCREEN_ON && !locked)) remind()
        }
    }

    override fun onBind(i: Intent?): IBinder? = null

    override fun onCreate() {
        super.onCreate()
        val pr = Prefs(this); Tr.lang = pr.lang.ifEmpty { "en" }
        val nm = getSystemService(NotificationManager::class.java)
        nm.createNotificationChannel(NotificationChannel("durood", Tr["durood"], NotificationManager.IMPORTANCE_MIN).apply { setShowBadge(false) })
        val open = PendingIntent.getActivity(this, 30, Intent(this, MainActivity::class.java).putExtra("tab", 0), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val n = Notification.Builder(this, "durood").setSmallIcon(R.drawable.ic_stat).setLargeIcon(Logo.big(this)).setContentTitle(Tr["durood"])
            .setContentText(Durood.PHRASES[0]).setContentIntent(open).setOngoing(true).build()
        if (Build.VERSION.SDK_INT >= 34) startForeground(78, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE) else startForeground(78, n)
        registerReceiver(rx, IntentFilter(Intent.ACTION_USER_PRESENT).apply { addAction(Intent.ACTION_SCREEN_ON) })
    }

    override fun onStartCommand(i: Intent?, flags: Int, id: Int) = START_STICKY

    private fun remind() {
        val pr = Prefs(this)
        if (!Durood.on(pr)) return
        val am = getSystemService(AudioManager::class.java)
        // played on a silent or vibrating phone too (it is a media sound); only during a call it is not
        if (am.mode != AudioManager.MODE_NORMAL) return
        // Friday, from Jumu'ah until the Asr vibration time (where there are two or more Jumu'ah prayers): no salawat
        if (Durood.pausedAt(this, java.time.ZonedDateTime.now())) return
        val now = System.currentTimeMillis()
        // one salawat at a time: not while one is playing, and never twice within a few seconds (the unlock can be announced twice)
        if (mp?.isPlaying == true || now - pr.sp.getLong("duroodLast", 0) < maxOf(Durood.gapMinutes(pr) * 60_000L, 6_000L)) return
        val src = Durood.sources(this)
        if (src.isEmpty()) return
        // in turn, or one at random
        val k = if (pr.sp.getBoolean("duroodRandom", true)) (src.indices).random() else pr.sp.getInt("duroodNext", 0)
        pr.sp.edit().putLong("duroodLast", now).putInt("duroodNext", k + 1).apply()
        mp?.release()
        mp = runCatching {
            MediaPlayer().apply {
                setAudioAttributes(android.media.AudioAttributes.Builder().setUsage(android.media.AudioAttributes.USAGE_MEDIA).setContentType(android.media.AudioAttributes.CONTENT_TYPE_MUSIC).build())
                setDataSource(this@DuroodService, src[k % src.size])
                setVolume(.7f, .7f); setOnCompletionListener { it.release(); mp = null }
                prepare(); start()
            }
        }.getOrNull()
    }

    override fun onDestroy() {
        runCatching { unregisterReceiver(rx) }
        mp?.release()
        super.onDestroy()
    }
}
