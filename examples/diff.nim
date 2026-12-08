# xylem:job xylem:math.diff
# xylem:function diff_nim

import std/math

proc diff_nim*(x, y: float): float =
  (if x >= y: x - y else: y - x)
