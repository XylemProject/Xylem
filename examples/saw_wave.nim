# xylem:job xylem:math.saw_wave
# xylem:function saw_wave_nim

import std/math

proc saw_wave_nim*(x: float): float =
  x - floor(x)
