-- xylem:job xylem:math.atan_deg
-- xylem:function atan_deg_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function atan_deg_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  return math.atan(x) * RAD_TO_DEG
end
