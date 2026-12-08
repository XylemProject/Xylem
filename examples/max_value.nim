# xylem:job xylem:math.max_value
# xylem:function max_value_nim

import std/math

proc max_value_nim*(left, right: float): float =
  if left > right:
    return left
  return right
