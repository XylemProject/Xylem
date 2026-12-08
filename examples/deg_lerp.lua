-- xylem:job xylem:math.deg_lerp
-- xylem:function deg_lerp_lua

function deg_lerp_lua(a, b, t)
  local d = (b - a + 180) % 360 - 180
  return a + d * t
end
