# xylem:job xylem:math.clamp01
# xylem:function clamp01_nim

import std/math

proc clamp01_nim*(x: float): float =
  (if x < 0.0: 0.0 elif x > 1.0: 1.0 else: x)
