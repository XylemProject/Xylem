-- xylem:job xylem:math.sine_in_out
-- xylem:function sine_in_out_lua

function sine_in_out_lua(t)
  return 0.5 * (1 - math.cos(math.pi * t))
end
