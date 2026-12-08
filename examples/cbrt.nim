# xylem:job xylem:math.cbrt
# xylem:function cbrt_nim

import std/math

proc cbrt_nim*(x: float): float =
  copySign(pow(abs(x), 1.0 / 3.0), x)
