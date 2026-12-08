# xylem:job xylem:math.clamp11
# xylem:function clamp11_nim

import std/math

proc clamp11_nim*(x: float): float =
  (if x < -1.0: -1.0 elif x > 1.0: 1.0 else: x)
