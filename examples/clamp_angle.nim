# xylem:job xylem:math.clamp_angle
# xylem:function clamp_angle_nim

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

proc clamp_angle_nim*(a, lo, hi: float): float =
  let span = pyMod(hi - lo, 360.0)
  let offs = pyMod(a - lo, 360.0)
  if offs <= span:
    return pyMod(lo + offs, 360.0)
  if offs - span <= 360.0 - offs:
    return pyMod(hi, 360.0)
  return pyMod(lo, 360.0)
