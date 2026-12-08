-- xylem:job xylem:math.project_3d
-- xylem:function project_3d_lua

function project_3d_lua(vx, vy, vz, ox, oy, oz)
  local denom = ox * ox + oy * oy + oz * oz
  if denom == 0 then
    return 0.0, 0.0, 0.0
  end
  local scale = (vx * ox + vy * oy + vz * oz) / denom
  return scale * ox, scale * oy, scale * oz
end
