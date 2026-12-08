# xylem:job xylem:math.radians
# xylem:function radians_nim

import std/math

proc pyRadians(x: float): float =
  # math.radians: x * (pi / 180)
  x * (PI / 180.0)

proc radians_nim*(d: float): float =
  pyRadians(d)
