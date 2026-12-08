// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_kt

fun is_power_of_two_kt(n: Long): Boolean = n > 0L && (n and (n - 1L)) == 0L
