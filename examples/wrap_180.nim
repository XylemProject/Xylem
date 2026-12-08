# xylem:job xylem:math.wrap_180
# xylem:function wrap_180_nim

import std/math

proc fmodC(x, y: cdouble): cdouble {.importc: "fmod", header: "<math.h>".}

proc pyMod(a, b: float): float =
  # Python float %: CPython float_rem
  var m = fmodC(a, b)
  if m != 0.0:
    if (b < 0.0) != (m < 0.0):
      m += b
  else:
    m = copySign(0.0, b)
  m

proc wrap_180_nim*(d: float): float =
  var r = pyMod(d, 360.0)
  if r > 180.0:
    r -= 360.0
  return r
