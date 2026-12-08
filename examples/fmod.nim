# xylem:job xylem:math.fmod
# xylem:function fmod_nim

import std/math

proc fmodC(x, y: cdouble): cdouble {.importc: "fmod", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc fmod_nim*(x, y: float): float =
  if not (isFin(x) and isFin(y)) or y == 0.0:
    return NaN
  return fmodC(x, y)
