# xylem:job xylem:math.smootherstep
# xylem:function smootherstep_nim

import std/math

proc smootherstep_nim*(edge0, edge1, x: float): float =
  let t = (x - edge0) / (edge1 - edge0)
  return (if 0.0 <= t and t <= 1.0: t * t * t * (t * (t * 6.0 - 15.0) + 10.0) elif t < 0.0: 0.0 else: 1.0)
