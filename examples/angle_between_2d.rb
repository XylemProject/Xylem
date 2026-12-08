# xylem:job xylem:math.angle_between_2d
# xylem:function angle_between_2d_rb

def angle_between_2d_rb(x1, y1, x2, y2)
  Math.atan2((x1 * y2 - y1 * x2).abs, x1 * x2 + y1 * y2)
end
