# xylem:job xylem:math.hypot_deg
# xylem:function hypot_deg_nim

import std/math

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc hypot_deg_nim*(a, b: float): float =
  let h = hypot(a, b)
  if h == 0.0:
    return NaN
  return pyDegrees(arcsin(a / h))
