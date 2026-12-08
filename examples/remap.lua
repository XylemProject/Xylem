-- xylem:job xylem:math.remap
-- xylem:function remap_lua

function remap_lua(x, in_min, in_max, out_min, out_max)
  return (x - in_min) / (in_max - in_min) * (out_max - out_min) + out_min
end
