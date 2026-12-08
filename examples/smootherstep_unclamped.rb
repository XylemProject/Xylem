# xylem:job xylem:math.smootherstep_unclamped
# xylem:function smootherstep_unclamped_rb

def smootherstep_unclamped_rb(edge0, edge1, x)
  return nil if edge0 == edge1
  t = (x - edge0).fdiv(edge1 - edge0)
  t * t * t * (t * (t * 6 - 15) + 10)
end
