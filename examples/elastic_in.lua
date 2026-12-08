-- xylem:job xylem:math.elastic_in
-- xylem:function elastic_in_lua

function elastic_in_lua(t)
  if t == 0 then
    return 0
  elseif t == 1 then
    return 1
  end
  return -(2 ^ (10 * t - 10)) * (t * 10 - 10.75) ^ 0.5
end
