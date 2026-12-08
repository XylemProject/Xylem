# xylem:job xylem:math.remap_safe
# xylem:function remap_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc remap_safe_nim*(x, in_min, in_max, out_min, out_max: float): float =
  if not (isFin(x) and isFin(in_min) and isFin(in_max) and isFin(out_min) and isFin(out_max)):
    return NaN
  if in_min == in_max:
    return NaN
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
