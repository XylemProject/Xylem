# xylem:job xylem:math.log2
# xylem:function log2_nim

import std/math

proc log2_nim*(x: float): float =
  if x <= 0.0:
    return NaN
  return log2(x)
