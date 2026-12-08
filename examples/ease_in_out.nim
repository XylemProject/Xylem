# xylem:job xylem:math.ease_in_out
# xylem:function ease_in_out_nim

import std/math

proc ease_in_out_nim*(t: float): float =
  (if t < 0.5: 2.0 * t * t else: -1.0 + (4.0 - 2.0 * t) * t)
