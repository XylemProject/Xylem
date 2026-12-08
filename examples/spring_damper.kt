// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_kt

fun spring_damper_kt(current: Double, target: Double, velocity: Double, k: Double, damping: Double, dt: Double): Pair<Double, Double> {
    val accel = k * (target - current) - damping * velocity
    val newVelocity = velocity + accel * dt
    val newCurrent = current + newVelocity * dt
    return Pair(newCurrent, newVelocity)
}
