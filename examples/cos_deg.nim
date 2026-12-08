# xylem:job xylem:math.cos_deg
# xylem:function cos_deg_nim

import std/math

proc pyRadians(x: float): float =
  # math.radians: x * (pi / 180)
  x * (PI / 180.0)

proc cos_deg_nim*(d: float): float =
  cos(pyRadians(d))
