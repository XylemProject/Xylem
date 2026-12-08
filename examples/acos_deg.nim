# xylem:job xylem:math.acos_deg
# xylem:function acos_deg_nim

import std/math

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc acos_deg_nim*(x: float): float =
  if x < -1.0 or x > 1.0:
    return NaN
  return pyDegrees(arccos(x))
