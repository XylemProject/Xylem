-- xylem:job xylem:math.expo_in
-- xylem:function expo_in_lua

function expo_in_lua(t)
  if t == 0 then
    return 0
  end
  return 2 ^ (10 * (t - 1))
end
