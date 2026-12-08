# xylem:job xylem:math.sign
# xylem:function sign_nim

import std/math

proc sign_nim*(value: float): float =
  if value < 0.0:
    return -1.0
  if value > 0.0:
    return 1.0
  return 0.0
