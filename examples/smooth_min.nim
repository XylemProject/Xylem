# xylem:job xylem:math.smooth_min
# xylem:function smooth_min_nim

import std/math

proc smooth_min_nim*(a, b, k: float): float =
  if k <= 0.0:
    return min(a, b)
  let h = max(k - abs(a - b), 0.0) / k
  return min(a, b) - h * h * k * 0.25
