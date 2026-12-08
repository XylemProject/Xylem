-- xylem:job xylem:physics.spring_damper
-- xylem:function spring_damper_lua

function spring_damper_lua(current, target, velocity, k, damping, dt)
  local accel = k * (target - current) - damping * velocity
  local new_velocity = velocity + accel * dt
  local new_current = current + new_velocity * dt
  return new_current, new_velocity
end
