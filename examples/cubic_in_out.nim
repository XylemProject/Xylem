# xylem:job xylem:math.cubic_in_out
# xylem:function cubic_in_out_nim

import std/math

proc cubic_in_out_nim*(t: float): float =
  (if t < 0.5: 4.0 * t * t * t else: 1.0 - 4.0 * pow(1.0 - t, 3.0))
