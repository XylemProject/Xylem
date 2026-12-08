-- xylem:job xylem:math.triangle_wave
-- xylem:function triangle_wave_lua

function triangle_wave_lua(x)
  return 1 - math.abs(2 * (x % 1) - 1)
end
