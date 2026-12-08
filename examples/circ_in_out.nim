# xylem:job xylem:math.circ_in_out
# xylem:function circ_in_out_nim

import std/math

proc circ_in_out_nim*(t: float): float =
  (if t < 0.5: 0.5 * (1.0 - pow(1.0 - 2.0 * t, 0.5)) else: 0.5 * (pow(2.0 * t - 1.0, 0.5) + 1.0))
