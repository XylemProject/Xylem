# xylem:job xylem:math.copysign
# xylem:function copysign_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc copysign_nim*(x, y: float): float =
  if not (isFin(x) and isFin(y)):
    return NaN
  if y < 0.0:
    return -abs(x)
  return abs(x)
