# xylem:job xylem:math.map_range
# xylem:function map_range_nim

import std/math

proc map_range_nim*(value, in_min, in_max, out_min, out_max: float): float =
  if in_max == in_min:
    return out_min
  let t = (value - in_min) / (in_max - in_min)
  return out_min + (out_max - out_min) * t
