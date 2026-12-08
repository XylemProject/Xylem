# xylem:job xylem:math.exp2_safe
# xylem:function exp2_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc exp2_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  # math.pow raises OverflowError on overflow: None
  let r = pow(2.0, x)
  if not isFin(r):
    return NaN
  return r
