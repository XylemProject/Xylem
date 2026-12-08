# xylem:job xylem:math.sine_in
# xylem:function sine_in_nim

import std/math

proc sine_in_nim*(t: float): float =
  1.0 - cos(t * PI / 2.0)
