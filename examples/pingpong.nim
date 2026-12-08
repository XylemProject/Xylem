# xylem:job xylem:math.pingpong
# xylem:function pingpong_nim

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

proc pingpong_nim*(x, length: float): float =
  abs(pyMod(x, 2.0 * length) - length)
