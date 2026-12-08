-- xylem:job xylem:math.sign
-- xylem:function sign_lua

function sign_lua(value)
  if value < 0 then
    return -1
  end
  if value > 0 then
    return 1
  end
  return 0
end
