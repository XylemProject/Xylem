# xylem:job xylem:math.angle_diff_deg
# xylem:function angle_diff_deg_rb

def angle_diff_deg_rb(a, b)
  d = (b - a + 180) % 360 - 180
  d = 180 if d == -180
  d
end
