# xylem:job xylem:math.smootherstep_safe
# xylem:function smootherstep_safe_rb

def smootherstep_safe_rb(edge0, edge1, x)
  return nil unless edge0.finite? && edge1.finite? && x.finite?
  return nil if edge0 == edge1
  t = (x - edge0).fdiv(edge1 - edge0)
  return 0.0 if t < 0
  return 1.0 if t > 1
  t * t * t * (t * (t * 6 - 15) + 10)
end
