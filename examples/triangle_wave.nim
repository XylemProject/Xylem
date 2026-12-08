# xylem:job xylem:math.triangle_wave
# xylem:function triangle_wave_nim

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

proc triangle_wave_nim*(x: float): float =
  1.0 - abs(2.0 * pyMod(x, 1.0) - 1.0)
