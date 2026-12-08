# xylem:job xylem:math.exp10_safe
# xylem:function exp10_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc exp10_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  # math.pow raises OverflowError on overflow: None
  let r = pow(10.0, x)
  if not isFin(r):
    return NaN
  return r
