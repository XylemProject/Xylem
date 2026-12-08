# xylem:job xylem:math.inverse_lerp_safe
# xylem:function inverse_lerp_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc inverse_lerp_safe_nim*(a, b, x: float): float =
  if not (isFin(a) and isFin(b) and isFin(x)):
    return NaN
  if a == b:
    return NaN
  return (x - a) / (b - a)
