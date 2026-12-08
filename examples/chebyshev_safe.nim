# xylem:job xylem:math.chebyshev_safe
# xylem:function chebyshev_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc isNone(x: float): bool =
  # None arrives as NaN
  x != x

proc chebyshev_safe_nim*(x1, y1, x2, y2: float): float =
  if isNone(x1) or isNone(y1) or isNone(x2) or isNone(y2):
    return NaN
  if not (isFin(x1) and isFin(y1) and isFin(x2) and isFin(y2)):
    return NaN
  return max(abs(x2 - x1), abs(y2 - y1))
