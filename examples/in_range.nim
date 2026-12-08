# xylem:job xylem:math.in_range
# xylem:function in_range_nim

import std/math

proc in_range_nim*(x, lo, hi: float): bool =
  lo <= x and x <= hi
