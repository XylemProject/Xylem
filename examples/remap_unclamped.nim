# xylem:job xylem:math.remap_unclamped
# xylem:function remap_unclamped_nim

import std/math

proc remap_unclamped_nim*(x, in_min, in_max, out_min, out_max: float): float =
  if in_min == in_max:
    return NaN
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
