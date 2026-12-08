# xylem:job xylem:math.exp_decay_safe
# xylem:function exp_decay_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc exp_decay_safe_nim*(value, rate, t: float): float =
  if not (isFin(value) and isFin(rate) and isFin(t)):
    return NaN
  if t < 0.0:
    return NaN
  return value * exp(-rate * t)
