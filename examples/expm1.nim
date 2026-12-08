# xylem:job xylem:math.expm1
# xylem:function expm1_nim

import std/math

proc expm1C(x: cdouble): cdouble {.importc: "expm1", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc expm1_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  return expm1C(x)
