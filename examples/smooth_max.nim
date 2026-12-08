# xylem:job xylem:math.smooth_max
# xylem:function smooth_max_nim

import std/math

proc smooth_max_nim*(a, b, k: float): float =
  if k <= 0.0:
    return max(a, b)
  let h = max(k - abs(a - b), 0.0) / k
  return max(a, b) + h * h * k * 0.25
