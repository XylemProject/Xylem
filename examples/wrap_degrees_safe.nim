# xylem:job xylem:math.wrap_degrees_safe
# xylem:function wrap_degrees_safe_nim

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

proc wrap_degrees_safe_nim*(d: float): float =
  if not (isFin(d)):
    return NaN
  return pyMod(d + 180.0, 360.0) - 180.0
