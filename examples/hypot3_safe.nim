# xylem:job xylem:math.hypot3_safe
# xylem:function hypot3_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc isNone(x: float): bool =
  # None arrives as NaN
  x != x

proc hypot3_safe_nim*(a, b, c: float): float =
  if isNone(a) or isNone(b) or isNone(c):
    return NaN
  if not (isFin(a) and isFin(b) and isFin(c)):
    return NaN
  return sqrt(a * a + b * b + c * c)
