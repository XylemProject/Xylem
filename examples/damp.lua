-- xylem:job xylem:math.damp
-- xylem:function damp_lua

function damp_lua(current, target, rate, dt)
  return current + (target - current) * (1 - math.exp(-rate * dt))
end
