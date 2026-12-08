-- xylem:job xylem:math.ease_in_out
-- xylem:function ease_in_out_lua

function ease_in_out_lua(t)
  if t < 0.5 then
    return 2 * t * t
  end
  return -1 + (4 - 2 * t) * t
end
