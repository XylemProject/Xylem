# xylem:job xylem:math.wrap_angle
# xylem:function wrap_angle_rb

def wrap_angle_rb(a)
  (a + Math::PI) % (2 * Math::PI) - Math::PI
end
