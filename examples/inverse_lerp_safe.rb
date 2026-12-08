# xylem:job xylem:math.inverse_lerp_safe
# xylem:function inverse_lerp_safe_rb

def inverse_lerp_safe_rb(a, b, x)
  return nil unless a.finite? && b.finite? && x.finite?
  return nil if a == b
  (x - a).fdiv(b - a)
end
