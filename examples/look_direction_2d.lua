-- xylem:job xylem:math.look_direction_2d
-- xylem:function look_direction_2d_lua

function look_direction_2d_lua(from_x, from_y, to_x, to_y)
  return math.atan(to_y - from_y, to_x - from_x)
end
