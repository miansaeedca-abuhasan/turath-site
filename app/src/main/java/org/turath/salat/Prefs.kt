package org.turath.salat

import android.content.Context
import android.content.SharedPreferences
import org.json.JSONArray
import org.json.JSONObject

/** prayers and other times the app knows */
enum class P { FAJR, SUNRISE, ISHRAQ, CHASHT, ZAWAL, DHUHR, ASR, MAGHRIB, ISHA, TAHAJJUD }

val FIVE = listOf(P.FAJR, P.DHUHR, P.ASR, P.MAGHRIB, P.ISHA)

/** sound for an alarm or reminder; a sound file missing from the app falls back to the phone's alarm tone */
/** muezzins whose recordings the app has */
enum class Mu(val city: String) { MULLA("makkah"), DAGHRIRI("makkah"), BUKHARI("madinah"), NABET("other"), MAGHRIBI("other"), BASIT("other"), HARAM("makkah"), SARHI("madinah"), MAJID("madinah"), SAAD("other"), ABDULLAH("other"), MALAYSIAN("other"), SYRIAN("other") }

enum class Snd(val raw: String?, val mu: Mu? = null, val phrase: String? = null) {
    // adhans (a «_fajr» file of the same name is used for Fajr when the app has one)
    ADHAN_MAKKAH("adhan_makkah", Mu.MULLA), ADHAN_DAGHRIRI("adhan_daghriri", Mu.DAGHRIRI), ADHAN_DAGHRIRI2("adhan_daghriri2", Mu.DAGHRIRI),
    ADHAN_MADINAH("adhan_madinah", Mu.BUKHARI), ADHAN_AQSA("adhan_aqsa"),
    // more adhans from the two Harams; the «F» ones are Fajr adhans («الصلاة خير من النوم») and are offered for Fajr only
    ADHAN_MULLA2("adhan_mulla2", Mu.MULLA), ADHAN_MAKKAH_ALL("adhan_makkah_all", Mu.HARAM), ADHAN_SARHI("adhan_sarhi", Mu.SARHI),
    ADHAN_F_MULLA("adhan_f_mulla", Mu.MULLA), ADHAN_F_DAGHRIRI("adhan_f_daghriri", Mu.DAGHRIRI), ADHAN_F_MAJID("adhan_f_majid", Mu.MAJID),
    // iqamah (for tahajjud, ishraq and duha), when the app has the recordings
    IQAMA_MAKKAH("iqama_makkah", Mu.MULLA, "iqama"), IQAMA_MAKKAH_S("iqama_makkah_short", Mu.MULLA, "iqama"),
    IQAMA_MADINAH("iqama_madinah", Mu.BUKHARI, "iqama"), IQAMA_MADINAH_S("iqama_madinah_short", Mu.BUKHARI, "iqama"),
    IQAMA_AQSA("iqama_aqsa", null, "iqama"), IQAMA_1("iqama_1", null, "iqama"), IQAMA_2("iqama_2", null, "iqama"),
    IQAMA_3("iqama_3", null, "iqama"), IQAMA_4("iqama_4", null, "iqama"),
    ADHAN_SAAD("adhan_saad", Mu.SAAD), ADHAN_BASIT("adhan_basit", Mu.BASIT), ADHAN_NABET("adhan_nabet", Mu.NABET), ADHAN_MAGHRIBI("adhan_maghribi", Mu.MAGHRIBI),
    ADHAN_ABDULLAH("adhan_abdullah", Mu.ABDULLAH), ADHAN_MALAYSIAN("adhan_malaysian_kid", Mu.MALAYSIAN), ADHAN_SYRIAN("adhan_syrian", Mu.SYRIAN),
    // short calls for alarms and reminders, cut from the adhans: «الصلاة خير من النوم», «حي على الصلاة», «أشهد أن لا إله إلا الله», «الله أكبر»
    KHAYR_MULLA("short_khayr_mulla", Mu.MULLA, "khayr"), KHAYR_BUKHARI("short_khayr_bukhari", Mu.BUKHARI, "khayr"),
    SHORT_HAYYA("short_hayya", Mu.MULLA, "hayya"), HAYYA_DAGHRIRI("short_hayya_daghriri", Mu.DAGHRIRI, "hayya"), HAYYA_BUKHARI("short_hayya_bukhari", Mu.BUKHARI, "hayya"),
    HAYYA_NABET("short_hayya_nabet", Mu.NABET, "hayya"), HAYYA_MAGHRIBI("short_hayya_maghribi", Mu.MAGHRIBI, "hayya"), HAYYA_BASIT("short_hayya_basit", Mu.BASIT, "hayya"),
    HAYYA_SAAD("short_hayya_saad", Mu.SAAD, "hayya"), MUHAMMAD_SAAD("short_muhammad_saad", Mu.SAAD, "muhammad"),
    SHORT_SHAHADA("short_shahada", Mu.MULLA, "shahada"), SHAHADA_DAGHRIRI("short_shahada_daghriri", Mu.DAGHRIRI, "shahada"), SHAHADA_BUKHARI("short_shahada_bukhari", Mu.BUKHARI, "shahada"),
    SHAHADA_NABET("short_shahada_nabet", Mu.NABET, "shahada"), SHAHADA_MAGHRIBI("short_shahada_maghribi", Mu.MAGHRIBI, "shahada"), SHAHADA_BASIT("short_shahada_basit", Mu.BASIT, "shahada"),
    SHORT_TAKBIR("short_takbir", Mu.MULLA, "takbir"), TAKBIRAT("takbirat_makkah", Mu.MULLA, "takbirat"),
    // birdsong
    BIRDS1("birds1"), NIGHTINGALE("birds_nightingale"), BLACKBIRD("birds_blackbird"), ROBIN("birds_robin"), SKYLARK("birds_skylark"),
    WREN("birds_wren"), CHORUS("birds_chorus"),
    CANARY("birds_canary"), CANARY2("birds_canary2"), CANARY3("birds_canary3"), CANARY4("birds_canary4"), CANARY5("birds_canary5"), CANARY6("birds_canary6"),
    CANARY7("birds_canary7"), CANARY8("birds_canary8"), CANARY9("birds_canary9"), CANARY10("birds_canary10"), GOLDFINCH("birds_goldfinch"), THRUSH("birds_thrush"), BLACKCAP("birds_blackcap"),
    ROOSTER("birds_rooster"), BULBUL("birds_bulbul"), LARK("birds_lark"), WARBLER("birds_warbler"), FINCH("birds_finch"), ORIOLE("birds_oriole"),
    // the du'a of the new moon (played by itself on the first night of a hijri month; not offered in the sound lists)
    DUA_HILAL("dua_hilal"), DUROOD_JUMUAH("durood_jumuah"),
    TONE(null), NOTIFY(null), SILENT(null);

    val adhan get() = name.startsWith("ADHAN")
    val fajrOnly get() = name.startsWith("ADHAN_F_")
    val bird get() = raw?.startsWith("birds") == true
    val short get() = phrase != null
    /** Makkah, Madinah or other (birds: "birds") */
    val city get() = when { bird -> "birds"; this == ADHAN_AQSA || phrase == "iqama" && mu == null -> "other"; else -> mu?.city ?: "phone" }
}

/** where a sound is chosen: the five prayers (adhans only), nafl times (iqamah, calls, birds), reminders and alarms (calls, birds) */
enum class SndUse { PRAYER, NAFL, REMINDER }

/** a reminder like «35 min before Fajr on Tuesday and Wednesday» */
data class Reminder(
    val id: Long, val label: String, val bases: List<P>, val minutes: Int, /* negative = before */
    val days: Int /* bit 0 = Monday … bit 6 = Sunday */, val sound: Snd, val on: Boolean
) {
    val base get() = bases.firstOrNull() ?: P.FAJR
    fun json() = JSONObject().put("id", id).put("label", label).put("base", base.name).put("bases", JSONArray().apply { bases.forEach { put(it.name) } })
        .put("min", minutes).put("days", days).put("snd", sound.name).put("on", on)

    companion object {
        fun from(o: JSONObject): Reminder {
            val b = o.optJSONArray("bases")?.let { a -> (0 until a.length()).mapNotNull { runCatching { P.valueOf(a.getString(it)) }.getOrNull() } }
                ?: listOf(P.valueOf(o.getString("base")))
            return Reminder(o.getLong("id"), o.optString("label"), b, o.getInt("min"), o.getInt("days"),
                runCatching { Snd.valueOf(o.getString("snd")) }.getOrDefault(Snd.NOTIFY), o.getBoolean("on"))
        }
    }
}

/** the user's own event in the calendar: on a date (hijri or gregorian), once, every month or every year,
 *  at a time of the clock or some minutes before / after a prayer */
data class CalEvent(
    val id: Long, val label: String, val hijri: Boolean, val y: Int, val m: Int, val d: Int,
    val repeat: String /* "once", "month", "year" */, val atMin: Int /* minutes after midnight, or -1 */,
    val base: P?, val offset: Int, val sound: Snd, val on: Boolean = true,
    /** for repeat "days", "weeks" or "months": every [step]-th day / week / month, counted from the date (always a Gregorian one) */
    val step: Int = 1
) {
    fun json() = JSONObject().put("id", id).put("label", label).put("hijri", hijri).put("y", y).put("m", m).put("d", d).put("rep", repeat)
        .put("at", atMin).put("base", base?.name ?: "").put("off", offset).put("snd", sound.name).put("on", on).put("step", step)
    /** does it fall on this day (gregorian date, with its hijri daytime date) */
    fun on(g: java.time.LocalDate, h: Hijri): Boolean {
        if (repeat == "days" || repeat == "weeks" || repeat == "months") {
            val a = runCatching { java.time.LocalDate.of(y, m, d) }.getOrNull() ?: return false
            if (g.isBefore(a)) return false
            val n = maxOf(1, step)
            return when (repeat) {
                "days" -> java.time.temporal.ChronoUnit.DAYS.between(a, g) % n == 0L
                "weeks" -> java.time.temporal.ChronoUnit.DAYS.between(a, g) % (7L * n) == 0L
                else -> { val k = java.time.temporal.ChronoUnit.MONTHS.between(a.withDayOfMonth(1), g.withDayOfMonth(1)); k % n == 0L && g.dayOfMonth == minOf(a.dayOfMonth, g.lengthOfMonth()) }
            }
        }
        val (yy, mm, dd) = if (hijri) Triple(h.year, h.month, h.day) else Triple(g.year, g.monthValue, g.dayOfMonth)
        return when (repeat) { "month" -> dd == d; "year" -> dd == d && mm == m && yy >= y; else -> dd == d && mm == m && yy == y }
    }
    companion object {
        fun from(o: JSONObject) = CalEvent(o.getLong("id"), o.optString("label"), o.optBoolean("hijri"), o.optInt("y"), o.optInt("m"), o.optInt("d"),
            o.optString("rep", "once"), o.optInt("at", -1), o.optString("base").takeIf { it.isNotEmpty() }?.let { runCatching { P.valueOf(it) }.getOrNull() },
            o.optInt("off"), runCatching { Snd.valueOf(o.optString("snd")) }.getOrDefault(Snd.NOTIFY), o.optBoolean("on", true), o.optInt("step", 1))
    }
}

data class Place(val name: String, val country: String, val lat: Double, val lng: Double, val tz: String)

/** all settings, kept in SharedPreferences */
class Prefs(ctx: Context) {
    val sp: SharedPreferences = ctx.getSharedPreferences("salat", Context.MODE_PRIVATE)

    var lang: String get() = (sp.getString("lang", "") ?: "").ifEmpty { "en" }; set(v) = sp.edit().putString("lang", v).apply()
    var place: Place?
        get() = sp.getString("place", null)?.let { val o = JSONObject(it); Place(o.getString("n"), o.getString("c"), o.getDouble("lat"), o.getDouble("lng"), o.getString("tz")) }
        set(v) = sp.edit().putString("place", v?.let { JSONObject().put("n", it.name).put("c", it.country).put("lat", it.lat).put("lng", it.lng).put("tz", it.tz).toString() }).apply()
    var placeByGps: Boolean get() = sp.getBoolean("gps", false); set(v) = sp.edit().putBoolean("gps", v).apply()

    /** "hanafi" or "shafii" (Shafi'i / Maliki / Hanbali / Salafi — the same times) */
    var school: String get() = sp.getString("school", "shafii") ?: "shafii"; set(v) = sp.edit().putString("school", v).apply()
    /** "" = the country's usual method */
    var method: String get() = sp.getString("method", "") ?: ""; set(v) = sp.edit().putString("method", v).apply()
    /** "auto" (the country's rules), "on" (+1 hour), "off" */
    var dst: String get() = sp.getString("dst", "auto") ?: "auto"; set(v) = sp.edit().putString("dst", v).apply()
    /** the compass of the qibla screen is turned by this many degrees (the user's own correction) */
    var qiblaOffset: Int get() = sp.getInt("qOff", 0); set(v) = sp.edit().putInt("qOff", v.coerceIn(-180, 180)).apply()
    var hijriAdjust: Int get() = sp.getInt("hadj", 0); set(v) = sp.edit().putInt("hadj", v).apply()
    /** the first day of the week in the calendar (1 = Monday … 6 = Saturday, 7 = Sunday) */
    var weekStart: Int get() = sp.getInt("wstart", 1); set(v) = sp.edit().putInt("wstart", v).apply()
    /** which phone volume the adhan and the other sounds follow: "media", "ring" or "alarm" */
    var volStream: String get() = sp.getString("vol", "media") ?: "media"; set(v) = sp.edit().putString("vol", v).apply()
    /** the adhan also when the phone is on silent / vibrate (then at the alarm volume) */
    var adhanInSilent: Boolean get() = sp.getBoolean("adhanSilent", true); set(v) = sp.edit().putBoolean("adhanSilent", v).apply()
    /** "time" (light by day, dark from Maghrib to sunrise), "dark", "light" or "phone" (as the phone) */
    var theme: String get() = sp.getString("theme", "time") ?: "time"; set(v) = sp.edit().putString("theme", v).apply()
    /** widgets: transparency of the background in percent (0 = solid, 100 = none), light or dark */
    var widgetAlpha: Int get() = sp.getInt("wAlpha", 20); set(v) = sp.edit().putInt("wAlpha", v.coerceIn(0, 100)).apply()
    var widgetLight: Boolean get() = sp.getBoolean("wLight", true); set(v) = sp.edit().putBoolean("wLight", v).apply()
    /** widgets: the colour of the border round the current prayer (an index of Pal.COLORS), the text colour (-1 = by the background; 0–7 Pal.COLORS; 8 black),
     *  the colour of the moving line (-1 = by the background), and the size of the texts in percent */
    var widgetAccent: Int get() = sp.getInt("wAccent", 0).coerceIn(0, Pal.COLORS.size - 1); set(v) = sp.edit().putInt("wAccent", v).apply()
    var widgetInk: Int get() = sp.getInt("wInk", -1).coerceIn(-1, Pal.COLORS.size); set(v) = sp.edit().putInt("wInk", v).apply()
    var widgetTicker: Int get() = sp.getInt("wTick", -1).coerceIn(-1, Pal.COLORS.size); set(v) = sp.edit().putInt("wTick", v).apply()
    var widgetSize: Int get() = sp.getInt("wSize", 100).coerceIn(70, 160); set(v) = sp.edit().putInt("wSize", v).apply()
    /** the app: the main colour (-1 = by the theme; 0–6 Pal.COLORS) and the size of all texts in percent */
    var appAccent: Int get() = sp.getInt("appAccent", -1).coerceIn(-1, 6); set(v) = sp.edit().putInt("appAccent", v).apply()
    var appFont: Int get() = sp.getInt("appFont", 100).coerceIn(70, 160); set(v) = sp.edit().putInt("appFont", v).apply()
    /** the user's own durood recordings (content URIs from the phone) */
    var duroodFiles: List<String>
        get() = sp.getString("duroodFiles", null)?.let { s -> val a = JSONArray(s); (0 until a.length()).map { a.getString(it) } } ?: emptyList()
        set(v) = sp.edit().putString("duroodFiles", JSONArray().apply { v.forEach { put(it) } }.toString()).apply()
    /** the temperature in Fahrenheit (false = Celsius) */
    var tempF: Boolean get() = sp.getBoolean("tempF", false); set(v) = sp.edit().putBoolean("tempF", v).apply()
    var h24: Boolean get() = sp.getBoolean("h24", false); set(v) = sp.edit().putBoolean("h24", v).apply()

    /** forget the stored value of these settings, so each goes back to its default */
    fun resetKeys(keys: List<String>) { val e = sp.edit(); for (k in keys) e.remove(k); e.apply() }
    fun adjust(p: P): Int = sp.getInt("adj_" + p.name, 0)
    fun setAdjust(p: P, v: Int) = sp.edit().putInt("adj_" + p.name, v.coerceIn(if (p == P.TAHAJJUD) -200 else -30, if (p == P.TAHAJJUD) 200 else 30)).apply()

    /** minutes after sunrise for ishraq, after sunrise for chasht, before dhuhr for the zawal (forbidden) time */
    var ishraqAfter: Int get() = sp.getInt("ishraq", 10); set(v) = sp.edit().putInt("ishraq", v).apply()
    var chashtAfter: Int get() = sp.getInt("chasht", 120); set(v) = sp.edit().putInt("chasht", v).apply()
    var zawalBefore: Int get() = sp.getInt("zawal", 10); set(v) = sp.edit().putInt("zawal", v).apply()

    // sound of each prayer and nafl time (adhan / short / birds / silent)
    fun sound(p: P): Snd = runCatching { Snd.valueOf(sp.getString("snd_" + p.name, null) ?: "") }.getOrElse { defaultSound(p) }
    fun setSound(p: P, s: Snd) { sp.edit().putString("snd_" + p.name, s.name).apply(); if (s.raw != null) sp.edit().putString("lastsnd_" + p.name, s.name).apply() }
    /** the last real sound chosen for a prayer (to go back to it from «notification only» / «silent») */
    fun lastSound(p: P): Snd = runCatching { Snd.valueOf(sp.getString("lastsnd_" + p.name, null) ?: "") }.getOrElse { if (p in FIVE) defaultSound(p) else Snd.NIGHTINGALE }
    /** the adhan of Friday's Dhuhr (Jumu'ah): Shaikh Hamad al-Daghriri unless the user chose another */
    var jumuahSound: Snd get() = runCatching { Snd.valueOf(sp.getString("snd_JUMUAH", null) ?: "") }.getOrElse { Snd.ADHAN_DAGHRIRI }
        set(v) = sp.edit().putString("snd_JUMUAH", v.name).apply().also { if (v.raw != null) sp.edit().putString("lastsnd_JUMUAH", v.name).apply() }
    val lastJumuah: Snd get() = runCatching { Snd.valueOf(sp.getString("lastsnd_JUMUAH", null) ?: "") }.getOrElse { Snd.ADHAN_DAGHRIRI }
    private fun defaultSound(p: P) = when (p) {
        // Fajr: Shaikh Ali Ahmad Mulla; Dhuhr: Abdul Basit; Asr: Nur ad-Din al-Maghribi; Maghrib: Hamad al-Daghriri; Isha: Saleh al-Nabet
        P.FAJR -> Snd.ADHAN_MAKKAH
        P.DHUHR -> Snd.ADHAN_DAGHRIRI
        P.ASR -> Snd.ADHAN_MAGHRIBI
        P.MAGHRIB -> Snd.ADHAN_DAGHRIRI
        P.ISHA -> Snd.ADHAN_NABET
        P.ISHRAQ -> Snd.NIGHTINGALE
        P.CHASHT -> Snd.BLACKBIRD
        else -> Snd.SILENT
    }

    // the phone on vibrate when each prayer comes in, for some minutes
    var vibrateMode: Boolean get() = sp.getBoolean("vib", false); set(v) = sp.edit().putBoolean("vib", v).apply()
    var vibrateMinutes: Int get() = sp.getInt("vibmin", 15); set(v) = sp.edit().putInt("vibmin", v).apply()
    fun vibrateFor(p: P): Boolean = sp.getBoolean("vib_" + p.name, true)
    fun setVibrateFor(p: P, v: Boolean) = sp.edit().putBoolean("vib_" + p.name, v).apply()

    // fasting: Monday / Thursday, and the white days (13–15)
    var ashura: Boolean get() = sp.getBoolean("ashura", true); set(v) = sp.edit().putBoolean("ashura", v).apply()
    var arafah: Boolean get() = sp.getBoolean("arafah", true); set(v) = sp.edit().putBoolean("arafah", v).apply()
    // takbirat: Eid al-Fitr (from the night of Eid until the prayer), the ten days of Dhul-Hijjah, after the prayers of Arafah and Tashreeq
    var takbirFitr: Boolean get() = sp.getBoolean("tkFitr", true); set(v) = sp.edit().putBoolean("tkFitr", v).apply()
    var takbirHijjah: Boolean get() = sp.getBoolean("tkHijjah", true); set(v) = sp.edit().putBoolean("tkHijjah", v).apply()
    var takbirTashreeq: Boolean get() = sp.getBoolean("tkTashreeq", true); set(v) = sp.edit().putBoolean("tkTashreeq", v).apply()
    // morning and evening adhkar
    var azkarMorning: Boolean get() = sp.getBoolean("azkarM", true); set(v) = sp.edit().putBoolean("azkarM", v).apply()
    var azkarEvening: Boolean get() = sp.getBoolean("azkarE", true); set(v) = sp.edit().putBoolean("azkarE", v).apply()
    /** a notification always showing the next prayer and its count */
    var persistent: Boolean get() = sp.getBoolean("persist", true); set(v) = sp.edit().putBoolean("persist", v).apply()
    var monThu: Boolean get() = sp.getBoolean("monthu", false); set(v) = sp.edit().putBoolean("monthu", v).apply()
    var hilalDua: Boolean get() = sp.getBoolean("hilalDua", true); set(v) = sp.edit().putBoolean("hilalDua", v).apply()
    var salJumuah: Boolean get() = sp.getBoolean("salJumuah", true); set(v) = sp.edit().putBoolean("salJumuah", v).apply()
    var beed: Boolean get() = sp.getBoolean("beed", false); set(v) = sp.edit().putBoolean("beed", v).apply()
    // Ramadan: suhoor alarm and iftar reminder every day; the phone on vibrate after Isha for the taraweeh
    var ramadan: Boolean get() = sp.getBoolean("ramadan", true); set(v) = sp.edit().putBoolean("ramadan", v).apply()
    var taraweehVib: Boolean get() = sp.getBoolean("tarvib", true); set(v) = sp.edit().putBoolean("tarvib", v).apply()
    var taraweehMinutes: Int get() = sp.getInt("tarmin", 90); set(v) = sp.edit().putInt("tarmin", v.coerceIn(60, 120)).apply()

    // Friday: the phone on vibrate from Dhuhr time for the khutbah and Jumu'ah prayer
    var jumuahVib: Boolean get() = sp.getBoolean("jumvib", true); set(v) = sp.edit().putBoolean("jumvib", v).apply()
    var jumuahMinutes: Int get() = sp.getInt("jummin", 60); set(v) = sp.edit().putInt("jummin", v.coerceIn(15, 150)).apply()
    // the phone on vibrate for each prayer on its own (key = FAJR, DHUHR, ASR, MAGHRIB, ISHA or JUMUAH, which is used instead of DHUHR on Fridays):
    // on / off, starting before or after the adhan, how many minutes from the adhan (0–120), and how many minutes it lasts (0–120); then the phone rings again
    fun defVibLen(k: String) = when (k) { "FAJR", "ASR" -> 25; "DHUHR", "MAGHRIB" -> 30; else -> 45 }
    /** the masjid's iqamah known: the vibration starts this many minutes before it (default per prayer) */
    fun defVibLead(k: String) = when (k) { "MAGHRIB" -> 5; "JUMUAH" -> 15; else -> 10 }
    fun vibByIq(k: String) = sp.getBoolean("vibI_$k", true)
    fun setVibByIq(k: String, v: Boolean) = sp.edit().putBoolean("vibI_$k", v).apply()
    fun vibLead(k: String) = sp.getInt("vibB_$k", defVibLead(k)).coerceIn(0, 60)
    fun setVibLead(k: String, v: Int) = sp.edit().putInt("vibB_$k", v.coerceIn(0, 60)).apply()
    fun vibOn(k: String) = sp.getBoolean("vibE_$k", true)
    fun setVibOn(k: String, v: Boolean) = sp.edit().putBoolean("vibE_$k", v).apply()
    fun vibAfter(k: String) = sp.getBoolean("vibA_$k", true)
    fun setVibAfter(k: String, v: Boolean) = sp.edit().putBoolean("vibA_$k", v).apply()
    fun vibFrom(k: String) = sp.getInt("vibF_$k", 0).coerceIn(0, 120)
    fun setVibFrom(k: String, v: Int) = sp.edit().putInt("vibF_$k", v.coerceIn(0, 120)).apply()
    fun vibLen(k: String) = sp.getInt("vibL_$k", defVibLen(k)).coerceIn(0, 180)
    fun setVibLen(k: String, v: Int) = sp.edit().putInt("vibL_$k", v.coerceIn(0, 180)).apply()

    /** a fasting day: Ramadan, Monday / Thursday, or an accepted white day (by the hijri date of its daytime) */
    fun fastDay(d: java.time.LocalDate): Boolean {
        val h = Schedule.hijriOf(this, d)
        return (ramadan && h.month == 9) ||
            (ashura && h.month == 1 && (h.day == 9 || h.day == 10)) || (arafah && h.month == 12 && h.day == 9) ||
            (monThu && (d.dayOfWeek == java.time.DayOfWeek.MONDAY || d.dayOfWeek == java.time.DayOfWeek.THURSDAY)) ||
            (beed && h.day in 13..15 && beedAccepted("${h.year}-${h.month}")) ||
            (qazaOn && d.toEpochDay() in qazaFrom..qazaTo)
    }
    /** voluntary or make-up fasts on the days the user chose (from … to, both included) */
    var qazaOn: Boolean get() = sp.getBoolean("qazaOn", false); set(v) = sp.edit().putBoolean("qazaOn", v).apply()
    var qazaFrom: Long get() = sp.getLong("qazaFrom", java.time.LocalDate.now().toEpochDay()); set(v) = sp.edit().putLong("qazaFrom", v).apply()
    var qazaTo: Long get() = sp.getLong("qazaTo", java.time.LocalDate.now().toEpochDay()); set(v) = sp.edit().putLong("qazaTo", v).apply()

    var suhoorBefore: Int get() = sp.getInt("suhoor", 45); set(v) = sp.edit().putInt("suhoor", v).apply()
    var iftarBefore: Int get() = sp.getInt("iftar", 15); set(v) = sp.edit().putInt("iftar", v).apply()
    var suhoorSound: Snd get() = runCatching { Snd.valueOf(sp.getString("suhoorsnd", "") ?: "") }.getOrDefault(Snd.SHORT_HAYYA); set(v) = sp.edit().putString("suhoorsnd", v.name).apply()
    /** hijri months (e.g. "1448-5") in which the white days' fast was accepted, and declined */
    fun beedAccepted(key: String) = sp.getStringSet("beedyes", emptySet())!!.contains(key)
    fun setBeed(key: String, yes: Boolean) {
        val k = if (yes) "beedyes" else "beedno"
        sp.edit().putStringSet(k, sp.getStringSet(k, emptySet())!! + key).apply()
    }
    fun beedDeclined(key: String) = sp.getStringSet("beedno", emptySet())!!.contains(key)

    // a reminder some minutes before and / or after each prayer (0 = none)
    fun before(p: P): Int = sp.getInt("pre_" + p.name, 0)
    fun setBefore(p: P, v: Int) = sp.edit().putInt("pre_" + p.name, v).apply()
    fun after(p: P): Int = sp.getInt("post_" + p.name, 0)
    fun setAfter(p: P, v: Int) = sp.edit().putInt("post_" + p.name, v).apply()
    var prePostSound: Snd get() = runCatching { Snd.valueOf(sp.getString("ppsnd", "") ?: "") }.getOrDefault(Snd.SHORT_HAYYA); set(v) = sp.edit().putString("ppsnd", v.name).apply()

    var reminders: List<Reminder>
        get() = sp.getString("rem", null)?.let { s -> val a = JSONArray(s); (0 until a.length()).map { Reminder.from(a.getJSONObject(it)) } } ?: defaultReminders()
        set(v) = sp.edit().putString("rem", JSONArray().apply { v.forEach { put(it.json()) } }.toString()).apply()

    private fun defaultReminders() = emptyList<Reminder>()

    /** the user's events; the first time, a default «Zakat» reminder (every year on the hijri date of the first opening, 9:00) is added — the user may change or delete it */
    var events: List<CalEvent>
        get() {
            val l = sp.getString("events", null)?.let { s -> val a = JSONArray(s); (0 until a.length()).map { CalEvent.from(a.getJSONObject(it)) } } ?: emptyList()
            if (sp.getBoolean("zakatSeed", false)) return l
            Tr.lang = lang.ifEmpty { "en" }
            // every year on the hijri day the app is first opened on (the first reminder one year later); the user may change the date, month, time and sound
            val hn = runCatching { Schedule.hijriOf(this, java.time.LocalDate.now()) }.getOrNull()
            val z = l + CalEvent(1448L, Tr["zakat"], true, (hn?.year ?: 1448) + 1, hn?.month ?: 9, hn?.day ?: 1, "year", 9 * 60, null, 0, Snd.NOTIFY)
            sp.edit().putBoolean("zakatSeed", true).putString("events", JSONArray().apply { z.forEach { put(it.json()) } }.toString()).apply()
            return z
        }
        set(v) = sp.edit().putBoolean("zakatSeed", true).putString("events", JSONArray().apply { v.forEach { put(it.json()) } }.toString()).apply()

    /** other cities shown with their times (Makkah, Madinah, al-Quds first) */
    val fixedCities = listOf(Place("Makkah", "SA", 21.4225, 39.8262, "Asia/Riyadh"), Place("Madinah", "SA", 24.4672, 39.6111, "Asia/Riyadh"),
        Place("Al-Quds", "PS", 31.7767, 35.2345, "Asia/Jerusalem"))
    /** Makkah, Madinah and Bayt al-Maqdis are always there; the user adds the others */
    /** the names the user picked for a spot (Malton …): the live location keeps such a name when the phone is near it */
    var labels: List<Place>
        get() = sp.getString("plabels", null)?.let { s -> runCatching { val a = JSONArray(s); (0 until a.length()).map { val o = a.getJSONObject(it); Place(o.getString("n"), o.getString("c"), o.getDouble("lat"), o.getDouble("lng"), o.getString("tz")) } }.getOrNull() } ?: emptyList()
        set(v) = sp.edit().putString("plabels", JSONArray().apply { v.forEach { put(JSONObject().put("n", it.name).put("c", it.country).put("lat", it.lat).put("lng", it.lng).put("tz", it.tz)) } }.toString()).apply()
    fun addLabel(p: Place) { labels = (listOf(p) + labels.filter { it.name != p.name }).take(12) }

    /** 0 day-month-year (as the widget), 1 month-day-year, 2 year-month-day, 3 as the phone is set */
    var dateFmt: Int get() = sp.getInt("dfmt", 0); set(v) = sp.edit().putInt("dfmt", v).apply()
    var clockStyle: Int get() = sp.getInt("clk", 0); set(v) = sp.edit().putInt("clk", v).apply()
    var bgStyle: Int get() = sp.getInt("bgs", 0); set(v) = sp.edit().putInt("bgs", v).apply()
    /** the compass reading: 0 the phone's fused sensor, 1 the magnetic one, 2 raw magnetometer + accelerometer */
    var declMode: Int get() = sp.getInt("dmode", 0); set(v) = sp.edit().putInt("dmode", v).apply()
    var mosqRadius: Int get() = sp.getInt("mrad", 5); set(v) = sp.edit().putInt("mrad", v).apply()
    var mosqStrict: Boolean get() = sp.getBoolean("mstrict", false); set(v) = sp.edit().putBoolean("mstrict", v).apply()
    var hiddenMosques: Set<String> get() = sp.getStringSet("mhide", emptySet())?.toSet() ?: emptySet(); set(v) = sp.edit().putStringSet("mhide", v.toSet()).apply()
    var compassSrc: Int get() = sp.getInt("csrc", 0); set(v) = sp.edit().putInt("csrc", v).apply()

    var worldCities: List<Place>
        get() = fixedCities + (sp.getString("world", null)?.let { s -> val a = JSONArray(s); (0 until a.length()).map { val o = a.getJSONObject(it); Place(o.getString("n"), o.getString("c"), o.getDouble("lat"), o.getDouble("lng"), o.getString("tz")) } } ?: emptyList())
            .filter { c -> fixedCities.none { it.name == c.name } }
        set(v) = sp.edit().putString("world", JSONArray().apply { v.filter { c -> fixedCities.none { it.name == c.name } }.forEach { put(JSONObject().put("n", it.name).put("c", it.country).put("lat", it.lat).put("lng", it.lng).put("tz", it.tz)) } }.toString()).apply()
}
