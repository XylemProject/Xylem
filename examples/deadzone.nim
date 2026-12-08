# xylem:job xylem:math.deadzone
# xylem:function deadzone_nim

import std/math

proc deadzone_nim*(value, threshold: float): float =
  var th = threshold
  if th < 0.0:
    th = -th
  if value < 0.0:
    if -value <= th:
      return 0.0
    return value
  if value <= th:
    return 0.0
  return value
