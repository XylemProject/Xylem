# xylem:job xylem:math.pulse_safe
# xylem:function pulse_safe_nim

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

proc pulse_safe_nim*(x, duty: float): float =
  if not (isFin(x) and isFin(duty)):
    return NaN
  if duty <= 0.0 or duty >= 1.0:
    return NaN
  return (if pyMod(x, 1.0) < duty: 1.0 else: 0.0)
