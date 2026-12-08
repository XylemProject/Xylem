// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_fs

let spring_damper_fs (current: float) (target: float) (velocity: float) (k: float) (damping: float) (dt: float) : float * float =
    let accel = k * (target - current) - damping * velocity
    let newVelocity = velocity + accel * dt
    let newCurrent = current + newVelocity * dt
    (newCurrent, newVelocity)
