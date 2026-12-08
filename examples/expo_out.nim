# xylem:job xylem:math.expo_out
# xylem:function expo_out_nim

import std/math

proc expo_out_nim*(t: float): float =
  (if t == 1.0: 1.0 else: 1.0 - pow(2.0, -10.0 * t))
