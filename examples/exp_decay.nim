# xylem:job xylem:math.exp_decay
# xylem:function exp_decay_nim

import std/math

proc exp_decay_nim*(value, rate, t: float): float =
  value * exp(-rate * t)
