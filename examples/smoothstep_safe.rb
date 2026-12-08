# xylem:job xylem:math.smoothstep_safe
# xylem:function smoothstep_safe_rb

def smoothstep_safe_rb(edge0, edge1, x)
  return nil unless edge0.finite? && edge1.finite? && x.finite?
  return nil if edge0 == edge1
  t = (x - edge0).fdiv(edge1 - edge0)
  t = 0 if t < 0
  t = 1 if t > 1
  t * t * (3 - 2 * t)
end
