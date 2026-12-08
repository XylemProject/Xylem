-- xylem:job xylem:math.next_power_of_two
-- xylem:function next_power_of_two_lua

function next_power_of_two_lua(n)
  local p = 1
  while p < n do
    p = p * 2
  end
  return p
end
