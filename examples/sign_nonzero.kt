// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_kt

fun sign_nonzero_kt(x: Double): Int = (if (x > 0.0) 1 else 0) - (if (x < 0.0) 1 else 0)
