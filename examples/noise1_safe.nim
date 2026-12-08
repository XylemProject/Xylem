# xylem:job xylem:math.noise1_safe
# xylem:function noise1_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc noise1_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  let i = int(floor(x))
  let f = x - float(i)
  let a = float((i * 1103515245 + 12345) and 0x7FFFFFFF) / float(0x7FFFFFFF)
  let b = float(((i + 1) * 1103515245 + 12345) and 0x7FFFFFFF) / float(0x7FFFFFFF)
  let u = f * f * (3.0 - 2.0 * f)
  return a + (b - a) * u
