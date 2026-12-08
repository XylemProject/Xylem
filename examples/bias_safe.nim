# xylem:job xylem:math.bias_safe
# xylem:function bias_safe_nim

import std/math

proc isFin(x: float): bool =
  x == x and x != Inf and x != NegInf

proc bias_safe_nim*(x, bias: float): float =
  if not (isFin(x) and isFin(bias)):
    return NaN
  return pow(x, ln(bias) / ln(0.5))
