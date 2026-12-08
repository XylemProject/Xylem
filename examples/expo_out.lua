-- xylem:job xylem:math.expo_out
-- xylem:function expo_out_lua

function expo_out_lua(t)
  if t == 1 then
    return 1
  end
  return 1 - 2 ^ (-10 * t)
end
