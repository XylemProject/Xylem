# xylem:job xylem:render.hsv_to_rgb
# xylem:function hsv_to_rgb_nim

import std/math

# Python float `%`: C fmod, then shifted into the divisor's sign (floor-mod).
proc pyFloatMod(x, y: float): float =
  result = x mod y
  if result != 0.0 and ((y < 0.0) != (result < 0.0)):
    result += y

proc hsv_to_rgb_nim*(h, s, v: float): (float, float, float) =
  if s == 0.0:
    return (v, v, v)
  let hh = pyFloatMod(h, 1.0) * 6.0
  let i = floor(hh)
  let f = hh - i
  let p = v * (1.0 - s)
  let q = v * (1.0 - s * f)
  let t = v * (1.0 - s * (1.0 - f))
  if i == 0.0:
    return (v, t, p)
  if i == 1.0:
    return (q, v, p)
  if i == 2.0:
    return (p, v, t)
  if i == 3.0:
    return (p, q, v)
  if i == 4.0:
    return (t, p, v)
  (v, p, q)
