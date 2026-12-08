-- xylem:job xylem:math.smooth_min
-- xylem:function smooth_min_lua

function smooth_min_lua(a, b, k)
  if k <= 0 then
    return math.min(a, b)
  end
  local h = math.max(k - math.abs(a - b), 0) / k
  return math.min(a, b) - h * h * k * 0.25
end
