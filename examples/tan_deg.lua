-- xylem:job xylem:math.tan_deg
-- xylem:function tan_deg_lua

local DEG_TO_RAD = math.pi / 180.0  -- Python math.radians

function tan_deg_lua(d)
  if d % 180 == 90 then
    return nil
  end
  return math.tan(d * DEG_TO_RAD)
end
