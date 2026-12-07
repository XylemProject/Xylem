# xylem:job xylem:math.smoothstep
# xylem:function smoothstep_rb

def smoothstep_rb(edge0, edge1, x)
  t = (x - edge0).fdiv(edge1 - edge0)   # true division, like Python's /
  t = 0 if t < 0
  t = 1 if t > 1
  t * t * (3 - 2 * t)
end
