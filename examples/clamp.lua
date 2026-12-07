-- xylem:job xylem:util.clamp
-- xylem:function clamp_lua

function clamp_lua(value, minimum, maximum)
  if value < minimum then
    return minimum
  end
  if value > maximum then
    return maximum
  end
  return value
end
