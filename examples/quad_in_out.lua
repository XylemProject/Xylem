-- xylem:job xylem:math.quad_in_out
-- xylem:function quad_in_out_lua

function quad_in_out_lua(t)
  if t < 0.5 then
    return 2 * t * t
  end
  return -1 + (4 - 2 * t) * t
end
