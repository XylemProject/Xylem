// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_kt

fun apply_gravity_kt(velocityY: Double, gravity: Double, dt: Double): Double = velocityY + gravity * dt
