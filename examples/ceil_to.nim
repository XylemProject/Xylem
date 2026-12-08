# xylem:job xylem:math.ceil_to
# xylem:function ceil_to_nim

import std/math

proc fmodC(x, y: cdouble): cdouble {.importc: "fmod", header: "<math.h>".}

proc pyFloorDiv(a, b: float): float =
  # Python float //: CPython float_floor_div
  let m = fmodC(a, b)
  var d = (a - m) / b
  if m != 0.0 and ((b < 0.0) != (m < 0.0)):
    d -= 1.0
  if d != 0.0:
    var f = floor(d)
    if d - f > 0.5:
      f += 1.0
    d = f
  else:
    d = copySign(0.0, a / b)
  d

proc ceil_to_nim*(x, step: float): float =
  pyFloorDiv(x + step - 1.0, step) * step
