# xylem:job xylem:math.median3
# xylem:function median3_nim

import std/math

proc median3_nim*(x, y, z: float): float =
  var a = x
  var b = y
  var c = z
  if a > b:
    swap(a, b)
  if b > c:
    swap(b, c)
  if a > b:
    swap(a, b)
  return b
