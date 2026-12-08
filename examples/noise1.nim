# xylem:job xylem:math.noise1
# xylem:function noise1_nim

import std/math

proc noise1_nim*(x: float): float =
  let i = int(floor(x))
  let f = x - float(i)
  let a = float((i * 1103515245 + 12345) and 0x7FFFFFFF) / float(0x7FFFFFFF)
  let b = float(((i + 1) * 1103515245 + 12345) and 0x7FFFFFFF) / float(0x7FFFFFFF)
  let u = f * f * (3.0 - 2.0 * f)
  return a + (b - a) * u
