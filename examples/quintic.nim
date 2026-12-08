# xylem:job xylem:math.quintic
# xylem:function quintic_nim

import std/math

proc quintic_nim*(t: float): float =
  t * t * t * t * t
