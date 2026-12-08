# xylem:job xylem:math.degrees
# xylem:function degrees_nim

import std/math

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc degrees_nim*(r: float): float =
  pyDegrees(r)
