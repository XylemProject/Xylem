# xylem:job xylem:math.asin_deg
# xylem:function asin_deg_nim

import std/math

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc asin_deg_nim*(x: float): float =
  if x < -1.0 or x > 1.0:
    return NaN
  return pyDegrees(arcsin(x))
