# xylem:job xylem:math.angle_lerp_deg
# xylem:function angle_lerp_deg_nim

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

proc angle_lerp_deg_nim*(a, b, t: float): float =
  let diff = pyMod(b - a + 180.0, 360.0) - 180.0
  return pyMod(a + diff * t, 360.0)
