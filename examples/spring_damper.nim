# xylem:job xylem:physics.spring_damper
# xylem:function spring_damper_nim

proc spring_damper_nim*(current, target, velocity, k, damping, dt: float): (float, float) =
  let accel = k * (target - current) - damping * velocity
  let new_velocity = velocity + accel * dt
  let new_current = current + new_velocity * dt
  (new_current, new_velocity)
