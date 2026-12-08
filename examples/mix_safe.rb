# xylem:job xylem:math.mix_safe
# xylem:function mix_safe_rb

def mix_safe_rb(a, b, t)
  return nil unless a.finite? && b.finite? && t.finite?
  a + (b - a) * t
end
