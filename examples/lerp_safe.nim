# xylem:job xylem:math.lerp_safe
# xylem:function lerp_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc lerp_safe_nim*(start, stop, t: float): float =
  if not (isFin(start) and isFin(stop) and isFin(t)):
    return NaN
  return start + (stop - start) * t
