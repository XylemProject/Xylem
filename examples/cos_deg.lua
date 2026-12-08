-- xylem:job xylem:math.cos_deg
-- xylem:function cos_deg_lua

local DEG_TO_RAD = math.pi / 180.0  -- Python math.radians

function cos_deg_lua(d)
  return math.cos(d * DEG_TO_RAD)
end
