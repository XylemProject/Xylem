# xylem:job xylem:math.smootherstep_safe
# xylem:function smootherstep_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc smootherstep_safe_nim*(edge0, edge1, x: float): float =
  if not (isFin(edge0) and isFin(edge1) and isFin(x)):
    return NaN
  if edge0 == edge1:
    return NaN
  let t = (x - edge0) / (edge1 - edge0)
  if t < 0.0:
    return 0.0
  if t > 1.0:
    return 1.0
  return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
