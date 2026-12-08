-- xylem:job xylem:physics.spring_damp
-- xylem:function spring_damp_lua

function spring_damp_lua(current, target, velocity, omega, dt)
  local x = omega * dt
  local decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
  local change = current - target
  local temp = (velocity + omega * change) * dt
  local new_velocity = (velocity - omega * temp) * decay
  local new_current = target + (change + temp) * decay
  return new_current, new_velocity
end
