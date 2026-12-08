-- xylem:job xylem:math.wrap_value
-- xylem:function wrap_value_lua

function wrap_value_lua(value, low, high)
  local span = high - low
  if span == 0 then
    return low
  end
  local offset = value - low
  return low + (offset % span)
end
