# xylem:job xylem:math.expo_in_out
# xylem:function expo_in_out_nim

import std/math

proc expo_in_out_nim*(t: float): float =
  (if t == 0.0: 0.0 elif t == 1.0: 1.0 elif t < 0.5: 0.5 * pow(2.0, 20.0 * t - 10.0) else: 1.0 - 0.5 * pow(2.0, -20.0 * t + 10.0))
