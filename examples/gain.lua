-- xylem:job xylem:math.gain
-- xylem:function gain_lua

function gain_lua(x)
  if x < 0.5 then
    return 0.5 * (2 * x) ^ 0.5
  end
  return 1 - 0.5 * (2 * (1 - x)) ^ 0.5
end
