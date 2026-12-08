# xylem:job xylem:math.remap
# xylem:function remap_nim

import std/math

proc remap_nim*(x, in_min, in_max, out_min, out_max: float): float =
  (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min
