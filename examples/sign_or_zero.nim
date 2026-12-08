# xylem:job xylem:math.sign_or_zero
# xylem:function sign_or_zero_nim

import std/math

proc sign_or_zero_nim*(x: float): float =
  (if x < 0.0: -1.0 elif x > 0.0: 1.0 else: 0.0)
