-- xylem:job xylem:math.max_value
-- xylem:function max_value_lua

function max_value_lua(left, right)
  if left > right then
    return left
  end
  return right
end
