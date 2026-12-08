# xylem:job xylem:math.sine_in_out
# xylem:function sine_in_out_nim

import std/math

proc sine_in_out_nim*(t: float): float =
  0.5 * (1.0 - cos(PI * t))
