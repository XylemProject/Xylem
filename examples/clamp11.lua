-- xylem:job xylem:math.clamp11
-- xylem:function clamp11_lua

function clamp11_lua(x)
  if x < -1 then
    return -1
  elseif x > 1 then
    return 1
  end
  return x
end
