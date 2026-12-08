// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_kt

fun apply_drag_kt(velocity: Double, drag: Double, dt: Double): Double = velocity * (1 - drag * dt)
