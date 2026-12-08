# xylem:job xylem:math.project_3d
# xylem:function project_3d_nim

proc project_3d_nim*(vx, vy, vz, ox, oy, oz: float): (float, float, float) =
  let denom = ox * ox + oy * oy + oz * oz
  if denom == 0.0:
    return (0.0, 0.0, 0.0)
  let scale = (vx * ox + vy * oy + vz * oz) / denom
  (scale * ox, scale * oy, scale * oz)
