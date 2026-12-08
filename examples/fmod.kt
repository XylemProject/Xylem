// xylem:job xylem:math.fmod
// xylem:function fmod_kt

fun fmod_kt(x: Double, y: Double): Double {
    if (!(x.isFinite() && y.isFinite()) || y == 0.0) {
        return Double.NaN
    }
    // Kotlin's Double % is C fmod (truncated), like math.fmod.
    return x % y
}
