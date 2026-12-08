# xylem:job xylem:math.look_direction_2d
# xylem:function look_direction_2d_rb

def look_direction_2d_rb(from_x, from_y, to_x, to_y)
  Math.atan2(to_y - from_y, to_x - from_x)
end
