# xylem:job xylem:math.smoothstep_unclamped
# xylem:function smoothstep_unclamped_rb

def smoothstep_unclamped_rb(edge0, edge1, x)
  return nil if edge0 == edge1
  t = (x - edge0).fdiv(edge1 - edge0)
  t * t * (3 - 2 * t)
end
