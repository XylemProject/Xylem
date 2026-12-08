-- xylem:job xylem:math.deadzone
-- xylem:function deadzone_lua

function deadzone_lua(value, threshold)
  if threshold < 0 then
    threshold = -threshold
  end
  if value < 0 then
    if -value <= threshold then
      return 0
    end
    return value
  end
  if value <= threshold then
    return 0
  end
  return value
end
