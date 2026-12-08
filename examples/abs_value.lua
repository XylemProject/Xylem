-- xylem:job xylem:math.abs_value
-- xylem:function abs_value_lua

function abs_value_lua(value)
  if value < 0 then
    return -value
  end
  return value
end
