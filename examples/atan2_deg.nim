# xylem:job xylem:math.atan2_deg
# xylem:function atan2_deg_nim

import std/math

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc atan2_deg_nim*(y, x: float): float =
  var r = pyDegrees(arctan2(y, x))
  if r <= -180.0:
    r += 360.0
  return r
