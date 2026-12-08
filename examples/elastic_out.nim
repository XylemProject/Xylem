# xylem:job xylem:math.elastic_out
# xylem:function elastic_out_nim

import std/math

proc elastic_out_nim*(t: float): float =
  (if t == 0.0: 0.0 elif t == 1.0: 1.0 else: pow(2.0, -10.0 * t) * pow(t * 10.0 - 0.75, 0.5) + 1.0)
