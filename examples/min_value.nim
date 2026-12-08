# xylem:job xylem:math.min_value
# xylem:function min_value_nim

import std/math

proc min_value_nim*(left, right: float): float =
  if left < right:
    return left
  return right
