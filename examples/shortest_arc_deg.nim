# xylem:job xylem:math.shortest_arc_deg
# xylem:function shortest_arc_deg_nim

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

proc shortest_arc_deg_nim*(a, b: float): float =
  var d = pyMod(b - a, 360.0)
  if d > 180.0:
    d -= 360.0
  return d
