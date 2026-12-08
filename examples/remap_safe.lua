-- xylem:job xylem:math.remap_safe
-- xylem:function remap_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function remap_safe_lua(x, in_min, in_max, out_min, out_max)
  if not (isfinite(x) and isfinite(in_min) and isfinite(in_max) and isfinite(out_min) and isfinite(out_max)) then
    return nil
  end
  if in_min == in_max then
    return nil
  end
  return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
end
