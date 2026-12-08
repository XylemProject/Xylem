# xylem:job xylem:math.wrap_pi
# xylem:function wrap_pi_nim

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

proc wrap_pi_nim*(a: float): float =
  var r = pyMod(a, 2.0 * PI)
  if r > PI:
    r -= 2.0 * PI
  return r
