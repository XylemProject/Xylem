-- xylem:job xylem:math.is_power_of_two
-- xylem:function is_power_of_two_lua

function is_power_of_two_lua(n)
  return n > 0 and (n & (n - 1)) == 0
end
