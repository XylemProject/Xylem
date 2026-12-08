-- xylem:job xylem:math.acos_deg
-- xylem:function acos_deg_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

function acos_deg_lua(x)
  if x < -1 or x > 1 then
    return nil
  end
  return math.acos(x) * RAD_TO_DEG
end
