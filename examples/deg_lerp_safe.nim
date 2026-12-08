# xylem:job xylem:math.deg_lerp_safe
# xylem:function deg_lerp_safe_nim

import std/math

proc fmodC(x, y: cdouble): cdouble {.importc: "fmod", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc pyMod(a, b: float): float =
  # Python float %: CPython float_rem
  var m = fmodC(a, b)
  if m != 0.0:
    if (b < 0.0) != (m < 0.0):
      m += b
  else:
    m = copySign(0.0, b)
  m

proc deg_lerp_safe_nim*(a, b, t: float): float =
  if not (isFin(a) and isFin(b) and isFin(t)):
    return NaN
  let d = pyMod(b - a + 180.0, 360.0) - 180.0
  return a + d * t
