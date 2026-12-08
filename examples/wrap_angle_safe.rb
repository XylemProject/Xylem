# xylem:job xylem:math.wrap_angle_safe
# xylem:function wrap_angle_safe_rb

def wrap_angle_safe_rb(a)
  return nil unless a.finite?
  (a + Math::PI) % (2 * Math::PI) - Math::PI
end
