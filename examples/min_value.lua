-- xylem:job xylem:math.min_value
-- xylem:function min_value_lua

function min_value_lua(left, right)
  if left < right then
    return left
  end
  return right
end
