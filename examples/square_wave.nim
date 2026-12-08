# xylem:job xylem:math.square_wave
# xylem:function square_wave_nim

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

proc square_wave_nim*(x: float): float =
  (if pyMod(x, 2.0) < 1.0: 1.0 else: 0.0)
