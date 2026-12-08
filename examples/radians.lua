-- xylem:job xylem:math.radians
-- xylem:function radians_lua

local DEG_TO_RAD = math.pi / 180.0  -- Python math.radians

function radians_lua(d)
  return d * DEG_TO_RAD
end
