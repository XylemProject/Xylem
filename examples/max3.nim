# xylem:job xylem:math.max3
# xylem:function max3_nim

import std/math

proc max3_nim*(x, y, z: float): float =
  let m = (if x >= y: x else: y)
  return (if m >= z: m else: z)
