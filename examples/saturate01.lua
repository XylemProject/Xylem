-- xylem:job xylem:math.saturate01
-- xylem:function saturate01_lua

function saturate01_lua(x)
  return math.min(1, math.max(0, x))
end
