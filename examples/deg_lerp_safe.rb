# xylem:job xylem:math.deg_lerp_safe
# xylem:function deg_lerp_safe_rb

def deg_lerp_safe_rb(a, b, t)
  return nil unless a.finite? && b.finite? && t.finite?
  d = (b - a + 180) % 360 - 180
  a + d * t
end
