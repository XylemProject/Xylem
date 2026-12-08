# xylem:job xylem:math.log2_safe
# xylem:function log2_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc log2_safe_nim*(x: float): float =
  if not isFin(x) or x <= 0.0:
    return NaN
  return log2(x)
