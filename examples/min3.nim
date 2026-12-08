# xylem:job xylem:math.min3
# xylem:function min3_nim

import std/math

proc min3_nim*(x, y, z: float): float =
  let m = (if x <= y: x else: y)
  return (if m <= z: m else: z)
