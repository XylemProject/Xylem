# xylem:job xylem:math.cross_2d
# xylem:function cross_2d_nim

proc cross_2d_nim*(x1, y1, x2, y2: float): float =
  x1 * y2 - y1 * x2
