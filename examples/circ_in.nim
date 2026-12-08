# xylem:job xylem:math.circ_in
# xylem:function circ_in_nim

import std/math

proc circ_in_nim*(t: float): float =
  1.0 - pow(1.0 - t, 0.5)
