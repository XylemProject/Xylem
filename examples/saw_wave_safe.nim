# xylem:job xylem:math.saw_wave_safe
# xylem:function saw_wave_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc saw_wave_safe_nim*(x: float): float =
  if not (isFin(x)):
    return NaN
  return x - floor(x)
