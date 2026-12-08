-- xylem:job xylem:math.approach
-- xylem:function approach_lua

function approach_lua(current, target, step)
  if step < 0 then
    step = -step
  end
  if current < target then
    local next_value = current + step
    if next_value > target then
      return target
    end
    return next_value
  end
  local next_value = current - step
  if next_value < target then
    return target
  end
  return next_value
end
