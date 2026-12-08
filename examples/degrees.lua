-- xylem:job xylem:math.degrees
-- xylem:function degrees_lua

local RAD_TO_DEG = 180.0 / math.pi  -- Python math.degrees

function degrees_lua(r)
  return r * RAD_TO_DEG
end
