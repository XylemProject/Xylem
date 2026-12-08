-- xylem:job xylem:math.expo_in_out
-- xylem:function expo_in_out_lua

function expo_in_out_lua(t)
  if t == 0 then
    return 0
  elseif t == 1 then
    return 1
  elseif t < 0.5 then
    return 0.5 * 2 ^ (20 * t - 10)
  end
  return 1 - 0.5 * 2 ^ (-20 * t + 10)
end
