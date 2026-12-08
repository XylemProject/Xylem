-- xylem:job xylem:math.map_range
-- xylem:function map_range_lua

function map_range_lua(value, in_min, in_max, out_min, out_max)
  if in_max == in_min then
    return out_min
  end
  local t = (value - in_min) / (in_max - in_min)
  return out_min + (out_max - out_min) * t
end
