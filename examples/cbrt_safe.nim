# xylem:job xylem:math.cbrt_safe
# xylem:function cbrt_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc cbrt_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  return copySign(pow(abs(x), 1.0 / 3.0), x)
