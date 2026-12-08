# xylem:job xylem:math.expo_in
# xylem:function expo_in_nim

import std/math

proc expo_in_nim*(t: float): float =
  (if t == 0.0: 0.0 else: pow(2.0, 10.0 * (t - 1.0)))
