# xylem:job xylem:math.smoothstep
# xylem:function smoothstep_nim

proc smoothstep_nim*(edge0, edge1, x: float): float =
  var t = (x - edge0) / (edge1 - edge0)
  if t < 0.0:
    t = 0.0
  if t > 1.0:
    t = 1.0
  t * t * (3.0 - 2.0 * t)
