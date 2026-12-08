-- xylem:job xylem:math.cubic_in_out
-- xylem:function cubic_in_out_lua

function cubic_in_out_lua(t)
  if t < 0.5 then
    return 4 * t * t * t
  end
  return 1 - 4 * (1 - t) ^ 3
end
