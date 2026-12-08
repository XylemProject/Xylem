-- xylem:job xylem:math.log
-- xylem:function log_lua

function log_lua(x)
  if x <= 0 then
    return nil
  end
  return math.log(x)
end
