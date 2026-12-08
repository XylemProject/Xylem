# xylem:job xylem:math.wrap_angle_safe
# xylem:function wrap_angle_safe_nim

import std/math

proc fmodC(x, y: cdouble): cdouble {.importc: "fmod", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc pyMod(a, b: float): float =
  # Python float %: CPython float_rem
  var m = fmodC(a, b)
  if m != 0.0:
    if (b < 0.0) != (m < 0.0):
      m += b
  else:
    m = copySign(0.0, b)
  m

proc wrap_angle_safe_nim*(a: float): float =
  if not (isFin(a)):
    return NaN
  return pyMod(a + PI, 2.0 * PI) - PI
