-- xylem:job xylem:math.asin_deg
-- xylem:function asin_deg_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

function asin_deg_lua(x)
  if x < -1 or x > 1 then
    return nil
  end
  return math.asin(x) * RAD_TO_DEG
end
