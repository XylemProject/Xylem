# xylem:job xylem:math.sinc
# xylem:function sinc_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc sinc_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  if x == 0.0:
    return 1.0
  return sin(x) / x
