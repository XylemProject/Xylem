# xylem:job xylem:math.lerp_angle
# xylem:function lerp_angle_rb

def lerp_angle_rb(a, b, t)
  d = (b - a + Math::PI) % (2 * Math::PI) - Math::PI
  a + d * t
end
