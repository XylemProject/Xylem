-- xylem:job xylem:math.wrap_angle
-- xylem:function wrap_angle_lua

function wrap_angle_lua(a)
  return (a + math.pi) % (2 * math.pi) - math.pi
end
