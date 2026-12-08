// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_fs

let spring_damp_fs (current: float) (target: float) (velocity: float) (omega: float) (dt: float) : float * float =
    let x = omega * dt
    let decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
    let change = current - target
    let temp = (velocity + omega * change) * dt
    let newVelocity = (velocity - omega * temp) * decay
    let newCurrent = target + (change + temp) * decay
    (newCurrent, newVelocity)
