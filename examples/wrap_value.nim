# xylem:job xylem:math.wrap_value
# xylem:function wrap_value_nim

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

proc wrap_value_nim*(value, lo, hi: float): float =
  let span = hi - lo
  if span == 0.0:
    return lo
  let offset = value - lo
  return lo + pyMod(offset, span)
