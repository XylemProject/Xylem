# xylem:job xylem:math.smoothstep01
# xylem:function smoothstep01_nim

import std/math

proc smoothstep01_nim*(t: float): float =
  t * t * (3.0 - 2.0 * t)
