-- xylem:job xylem:math.log10
-- xylem:function log10_lua

function log10_lua(x)
  if x <= 0 then
    return nil
  end
  return math.log(x, 10)
end
