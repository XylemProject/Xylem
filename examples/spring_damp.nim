# xylem:job xylem:physics.spring_damp
# xylem:function spring_damp_nim

proc spring_damp_nim*(current, target, velocity, omega, dt: float): (float, float) =
  let x = omega * dt
  let decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
  let change = current - target
  let temp = (velocity + omega * change) * dt
  let new_velocity = (velocity - omega * temp) * decay
  let new_current = target + (change + temp) * decay
  (new_current, new_velocity)
