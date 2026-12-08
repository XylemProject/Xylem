# xylem:job xylem:math.project_3d
# xylem:function project_3d_rb

def project_3d_rb(vx, vy, vz, ox, oy, oz)
  denom = ox * ox + oy * oy + oz * oz
  return [0.0, 0.0, 0.0] if denom == 0
  scale = (vx * ox + vy * oy + vz * oz).fdiv(denom)
  [scale * ox, scale * oy, scale * oz]
end
