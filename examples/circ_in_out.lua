-- xylem:job xylem:math.circ_in_out
-- xylem:function circ_in_out_lua

function circ_in_out_lua(t)
  if t < 0.5 then
    return 0.5 * (1 - (1 - 2 * t) ^ 0.5)
  end
  return 0.5 * ((2 * t - 1) ^ 0.5 + 1)
end
