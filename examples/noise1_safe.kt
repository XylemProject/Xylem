// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_kt

import kotlin.math.*

fun noise1_safe_kt(x: Double): Double {
    if (!x.isFinite()) {
        return Double.NaN
    }
    // Python ints are unbounded; the & 0x7FFFFFFF mask keeps only the low 31 bits,
    // which 64-bit wrapping multiplication preserves.
    val i = floor(x).toLong()
    val f = x - i
    val a = ((i * 1103515245L + 12345L) and 0x7FFFFFFFL).toDouble() / 0x7FFFFFFF
    val b = (((i + 1) * 1103515245L + 12345L) and 0x7FFFFFFFL).toDouble() / 0x7FFFFFFF
    val u = f * f * (3 - 2 * f)
    return a + (b - a) * u
}
