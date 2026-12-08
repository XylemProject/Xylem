-- xylem:job xylem:math.smooth_max
-- xylem:function smooth_max_lua

function smooth_max_lua(a, b, k)
  if k <= 0 then
    return math.max(a, b)
  end
  local h = math.max(k - math.abs(a - b), 0) / k
  return math.max(a, b) + h * h * k * 0.25
end
