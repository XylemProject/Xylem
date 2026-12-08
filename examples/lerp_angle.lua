-- xylem:job xylem:math.lerp_angle
-- xylem:function lerp_angle_lua

function lerp_angle_lua(a, b, t)
  local d = (b - a + math.pi) % (2 * math.pi) - math.pi
  return a + d * t
end
