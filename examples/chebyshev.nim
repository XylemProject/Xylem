# xylem:job xylem:math.chebyshev
# xylem:function chebyshev_nim

import std/math

proc chebyshev_nim*(x1, y1, x2, y2: float): float =
  max(abs(x2 - x1), abs(y2 - y1))
