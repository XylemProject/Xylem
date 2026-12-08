# xylem:job xylem:math.abs_value
# xylem:function abs_value_nim

import std/math

proc abs_value_nim*(value: float): float =
  if value < 0.0:
    return -value
  return value
