# xylem:job xylem:math.sign_nonzero
# xylem:function sign_nonzero_nim

import std/math

proc sign_nonzero_nim*(x: float): float =
  float(ord(x > 0.0)) - float(ord(x < 0.0))
