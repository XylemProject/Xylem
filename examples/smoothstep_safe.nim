# xylem:job xylem:math.smoothstep_safe
# xylem:function smoothstep_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc smoothstep_safe_nim*(edge0, edge1, x: float): float =
  if not (isFin(edge0) and isFin(edge1) and isFin(x)):
    return NaN
  if edge0 == edge1:
    return NaN
  var t = (x - edge0) / (edge1 - edge0)
  if t < 0.0:
    t = 0.0
  if t > 1.0:
    t = 1.0
  return t * t * (3.0 - 2.0 * t)
