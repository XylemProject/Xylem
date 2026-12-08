# xylem:job xylem:math.approx_equal
# xylem:function approx_equal_nim
# xylem:returns optional_bool

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc approx_equal_nim*(x, y, eps: float): int =
  if not (isFin(x) and isFin(y) and isFin(eps)) or eps < 0.0:
    return -1
  return (if abs(x - y) <= eps: 1 else: 0)
