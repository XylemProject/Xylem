# xylem:job xylem:math.remainder
# xylem:function remainder_nim

import std/math

proc remainderC(x, y: cdouble): cdouble {.importc: "remainder", header: "<math.h>".}

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc remainder_nim*(x, y: float): float =
  if not (isFin(x) and isFin(y)) or y == 0.0:
    return NaN
  return remainderC(x, y)
