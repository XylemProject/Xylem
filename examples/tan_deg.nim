# xylem:job xylem:math.tan_deg
# xylem:function tan_deg_nim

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

proc pyRadians(x: float): float =
  # math.radians: x * (pi / 180)
  x * (PI / 180.0)

proc tan_deg_nim*(d: float): float =
  if pyMod(d, 180.0) == 90.0:
    return NaN
  return tan(pyRadians(d))
