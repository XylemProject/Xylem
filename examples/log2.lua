-- xylem:job xylem:math.log2
-- xylem:function log2_lua

function log2_lua(x)
  if x <= 0 then
    return nil
  end
  return math.log(x, 2)
end
