-- xylem:job xylem:math.exp_decay
-- xylem:function exp_decay_lua

function exp_decay_lua(value, rate, t)
  return value * math.exp(-rate * t)
end
