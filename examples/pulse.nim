# xylem:job xylem:math.pulse
# xylem:function pulse_nim

import std/math

proc pulse_nim*(x, lo, hi: float): float =
  (if lo <= x and x <= hi: 1.0 else: 0.0)
