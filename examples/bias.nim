# xylem:job xylem:math.bias
# xylem:function bias_nim

import std/math

proc bias_nim*(x, bias: float): float =
  pow(x, ln(bias) / ln(0.5))
