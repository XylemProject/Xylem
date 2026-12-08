# xylem:job xylem:math.bounce_out
# xylem:function bounce_out_nim

import std/math

proc bounceOut(t: float): float =
  if t < 1.0 / 2.75: 7.5625 * t * t
  elif t < 2.0 / 2.75: 7.5625 * pow(t - 1.5 / 2.75, 2.0) + 0.75
  elif t < 2.5 / 2.75: 7.5625 * pow(t - 2.25 / 2.75, 2.0) + 0.9375
  else: 7.5625 * pow(t - 2.625 / 2.75, 2.0) + 0.984375

proc bounce_out_nim*(t: float): float =
  bounceOut(t)
