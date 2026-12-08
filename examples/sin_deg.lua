-- xylem:job xylem:math.sin_deg
-- xylem:function sin_deg_lua

local DEG_TO_RAD = math.pi / 180.0  -- Python math.radians

function sin_deg_lua(d)
  return math.sin(d * DEG_TO_RAD)
end
