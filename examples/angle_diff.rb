# xylem:job xylem:math.angle_diff
# xylem:function angle_diff_rb

def angle_diff_rb(a, b)
  (b - a + Math::PI) % (2 * Math::PI) - Math::PI
end
