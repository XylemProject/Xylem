# xylem:job xylem:math.pow_safe
# xylem:function pow_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc pow_safe_nim*(base, exponent: float): float =
  if base < 0.0 and not (isFin(exponent) and floor(exponent) == exponent):
    return 0.0
  return pow(base, exponent)
