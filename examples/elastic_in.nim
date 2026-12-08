# xylem:job xylem:math.elastic_in
# xylem:function elastic_in_nim

import std/math

proc elastic_in_nim*(t: float): float =
  (if t == 0.0: 0.0 elif t == 1.0: 1.0 else: -pow(2.0, 10.0 * t - 10.0) * pow(t * 10.0 - 10.75, 0.5))
