-- xylem:job xylem:math.sign_or_zero
-- xylem:function sign_or_zero_lua

function sign_or_zero_lua(x)
  if x < 0 then
    return -1
  elseif x > 0 then
    return 1
  end
  return 0
end
