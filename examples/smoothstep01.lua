-- xylem:job xylem:math.smoothstep01
-- xylem:function smoothstep01_lua

function smoothstep01_lua(t)
  return t * t * (3 - 2 * t)
end
