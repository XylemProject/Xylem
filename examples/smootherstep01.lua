-- xylem:job xylem:math.smootherstep01
-- xylem:function smootherstep01_lua

function smootherstep01_lua(t)
  return t * t * t * (t * (t * 6 - 15) + 10)
end
