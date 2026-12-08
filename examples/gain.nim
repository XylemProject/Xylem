# xylem:job xylem:math.gain
# xylem:function gain_nim

import std/math

proc gain_nim*(x: float): float =
  (if x < 0.5: 0.5 * pow(2.0 * x, 0.5) else: 1.0 - 0.5 * pow(2.0 * (1.0 - x), 0.5))
