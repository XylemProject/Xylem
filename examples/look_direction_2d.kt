// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_kt

fun look_direction_2d_kt(from_x: Double, from_y: Double, to_x: Double, to_y: Double): Double =
    kotlin.math.atan2(to_y - from_y, to_x - from_x)
