# xylem:job xylem:render.rgb_to_hsv
# xylem:function rgb_to_hsv_nim

import std/math

# Python float `%`: C fmod, then shifted into the divisor's sign (floor-mod).
proc pyFloatMod(x, y: float): float =
  result = x mod y
  if result != 0.0 and ((y < 0.0) != (result < 0.0)):
    result += y

proc rgb_to_hsv_nim*(r, g, b: float): (float, float, float) =
  let hi = max(max(r, g), b)
  let lo = min(min(r, g), b)
  if hi == lo:
    return (0.0, 0.0, hi)
  let d = hi - lo
  let s = d / hi
  var h: float
  if hi == r:
    h = pyFloatMod((g - b) / d, 6.0)
  elif hi == g:
    h = (b - r) / d + 2.0
  else:
    h = (r - g) / d + 4.0
  (h / 6.0, s, hi)
