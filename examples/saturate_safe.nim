# xylem:job xylem:math.saturate_safe
# xylem:function saturate_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc saturate_safe_nim*(value: float): float =
  if not (isFin(value)):
    return NaN
  if value < 0.0:
    return 0.0
  if value > 1.0:
    return 1.0
  return value
