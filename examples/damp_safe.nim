# xylem:job xylem:math.damp_safe
# xylem:function damp_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc damp_safe_nim*(current, target, rate, dt: float): float =
  if not (isFin(current) and isFin(target) and isFin(rate) and isFin(dt)):
    return NaN
  if dt <= 0.0:
    return NaN
  return current + (target - current) * (1.0 - exp(-rate * dt))
