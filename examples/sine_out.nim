# xylem:job xylem:math.sine_out
# xylem:function sine_out_nim

import std/math

proc sine_out_nim*(t: float): float =
  sin(t * PI / 2.0)
