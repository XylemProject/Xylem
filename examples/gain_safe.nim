# xylem:job xylem:math.gain_safe
# xylem:function gain_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc gain_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  return (if x < 0.5: 0.5 * pow(2.0 * x, 0.5) else: 1.0 - 0.5 * pow(2.0 * (1.0 - x), 0.5))
