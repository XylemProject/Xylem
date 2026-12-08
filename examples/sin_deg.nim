# xylem:job xylem:math.sin_deg
# xylem:function sin_deg_nim

import std/math

proc pyRadians(x: float): float =
  # math.radians: x * (pi / 180)
  x * (PI / 180.0)

proc sin_deg_nim*(d: float): float =
  sin(pyRadians(d))
