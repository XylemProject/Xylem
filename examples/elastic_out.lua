-- xylem:job xylem:math.elastic_out
-- xylem:function elastic_out_lua

function elastic_out_lua(t)
  if t == 0 then
    return 0
  elseif t == 1 then
    return 1
  end
  return 2 ^ (-10 * t) * (t * 10 - 0.75) ^ 0.5 + 1
end
