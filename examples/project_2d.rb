# xylem:job xylem:math.project_2d
# xylem:function project_2d_rb

def project_2d_rb(vx, vy, ox, oy)
  denom = ox * ox + oy * oy
  return [0.0, 0.0] if denom == 0
  scale = (vx * ox + vy * oy).fdiv(denom)
  [scale * ox, scale * oy]
end
