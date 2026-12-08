# xylem:job xylem:math.atan_deg
# xylem:function atan_deg_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc pyDegrees(x: float): float =
  # math.degrees: x * (180 / pi)
  x * (180.0 / PI)

proc atan_deg_nim*(x: float): float =
  if not isFin(x):
    return NaN
  return pyDegrees(arctan(x))
