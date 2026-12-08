# xylem:job xylem:math.saturate01
# xylem:function saturate01_nim

import std/math

proc saturate01_nim*(x: float): float =
  min(1.0, max(0.0, x))
