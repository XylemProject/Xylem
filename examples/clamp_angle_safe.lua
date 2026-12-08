-- xylem:job xylem:math.clamp_angle_safe
-- xylem:function clamp_angle_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function clamp_angle_safe_lua(a, lo, hi)
  if not (isfinite(a) and isfinite(lo) and isfinite(hi)) then
    return nil
  end
  local span = (hi - lo) % 360
  local off = (a - lo) % 360
  if off <= span then
    return (lo + off) % 360
  end
  if off - span <= 360 - off then
    return hi % 360
  end
  return lo % 360
end
