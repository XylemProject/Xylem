-- xylem:job xylem:math.angle_diff
-- xylem:function angle_diff_lua

function angle_diff_lua(a, b)
  return (b - a + math.pi) % (2 * math.pi) - math.pi
end
