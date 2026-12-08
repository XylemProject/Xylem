# xylem:job xylem:math.approach
# xylem:function approach_nim

import std/math

proc approach_nim*(current, target, step: float): float =
  var s = step
  if s < 0.0:
    s = -s
  if current < target:
    let nextValue = current + s
    if nextValue > target:
      return target
    return nextValue
  let nextValue = current - s
  if nextValue < target:
    return target
  return nextValue
