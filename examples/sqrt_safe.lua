-- xylem:job xylem:math.sqrt_safe
-- xylem:function sqrt_safe_lua

function sqrt_safe_lua(x)
  if x < 0 then
    return nil
  end
  return math.sqrt(x)
end
