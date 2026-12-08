# xylem:job xylem:math.log1p
# xylem:function log1p_nim

import std/math

proc log1pC(x: cdouble): cdouble {.importc: "log1p", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc log1p_nim*(x: float): float =
  if not isFin(x) or x <= -1.0:
    return NaN
  return log1pC(x)
