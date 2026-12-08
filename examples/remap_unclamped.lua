-- xylem:job xylem:math.remap_unclamped
-- xylem:function remap_unclamped_lua

function remap_unclamped_lua(x, in_min, in_max, out_min, out_max)
  if in_min == in_max then
    return nil
  end
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
end
