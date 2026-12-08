-- xylem:job xylem:math.hypot_deg
-- xylem:function hypot_deg_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

-- Python math.hypot for two finite values.
local function hypot(a, b)
  return math.sqrt(a * a + b * b)
end

function hypot_deg_lua(a, b)
  local h = hypot(a, b)
  if h == 0 then
    return nil
  end
  return math.asin(a / h) * RAD_TO_DEG
end
