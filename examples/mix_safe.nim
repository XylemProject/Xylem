# xylem:job xylem:math.mix_safe
# xylem:function mix_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc mix_safe_nim*(a, b, t: float): float =
  if not (isFin(a) and isFin(b) and isFin(t)):
    return NaN
  return a + (b - a) * t
