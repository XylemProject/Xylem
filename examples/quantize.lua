-- xylem:job xylem:math.quantize
-- xylem:function quantize_lua

function quantize_lua(x, step)
  return ((x / step) // 1) * step
end
