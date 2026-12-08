-- xylem:job xylem:math.clamp01
-- xylem:function clamp01_lua

function clamp01_lua(x)
  if x < 0 then
    return 0
  elseif x > 1 then
    return 1
  end
  return x
end
