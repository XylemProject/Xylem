# xylem:job xylem:math.project_2d
# xylem:function project_2d_nim

proc project_2d_nim*(vx, vy, ox, oy: float): (float, float) =
  let denom = ox * ox + oy * oy
  if denom == 0.0:
    return (0.0, 0.0)
  let scale = (vx * ox + vy * oy) / denom
  (scale * ox, scale * oy)
