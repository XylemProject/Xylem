// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_kt

fun spring_damp_kt(current: Double, target: Double, velocity: Double, omega: Double, dt: Double): Pair<Double, Double> {
    val x = omega * dt
    val decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
    val change = current - target
    val temp = (velocity + omega * change) * dt
    val newVelocity = (velocity - omega * temp) * decay
    val newCurrent = target + (change + temp) * decay
    return Pair(newCurrent, newVelocity)
}
