# xylem:job xylem:math.smootherstep
# xylem:function smootherstep_rb

def smootherstep_rb(edge0, edge1, x)
  t = (x - edge0).fdiv(edge1 - edge0)
  return t * t * t * (t * (t * 6 - 15) + 10) if 0 <= t && t <= 1
  t < 0 ? 0 : 1
end
