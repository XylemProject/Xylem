# xylem:job xylem:physics.spring_damper
# xylem:function spring_damper_rb

def spring_damper_rb(current, target, velocity, k, damping, dt)
  accel = k * (target - current) - damping * velocity
  new_velocity = velocity + accel * dt
  new_current = current + new_velocity * dt
  [new_current, new_velocity]
end
