# xylem:job xylem:math.hypot_safe
# xylem:function hypot_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc isNone(x: float): bool =
  # None arrives as NaN
  x != x

proc hypot_safe_nim*(a, b: float): float =
  if isNone(a) or isNone(b):
    return NaN
  if not (isFin(a) and isFin(b)):
    return NaN
  return hypot(a, b)
