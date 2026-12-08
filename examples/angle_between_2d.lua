-- xylem:job xylem:math.angle_between_2d
-- xylem:function angle_between_2d_lua

function angle_between_2d_lua(x1, y1, x2, y2)
  return math.atan(math.abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2)
end
