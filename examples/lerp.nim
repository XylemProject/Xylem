# xylem:job xylem:math.lerp
# xylem:function lerp_nim

proc lerp_nim*(start, stop, t: float): float =
  start + (stop - start) * t
