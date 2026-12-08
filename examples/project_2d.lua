-- xylem:job xylem:math.project_2d
-- xylem:function project_2d_lua

function project_2d_lua(vx, vy, ox, oy)
  local denom = ox * ox + oy * oy
  if denom == 0 then
    return 0.0, 0.0
  end
  local scale = (vx * ox + vy * oy) / denom
  return scale * ox, scale * oy
end
