-- xylem:job xylem:math.atan2_deg
-- xylem:function atan2_deg_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

function atan2_deg_lua(y, x)
  local r = math.atan(y, x) * RAD_TO_DEG
  if r <= -180 then
    r = r + 360
  end
  return r
end
