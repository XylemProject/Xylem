-- xylem:job xylem:math.square_wave
-- xylem:function square_wave_lua

function square_wave_lua(x)
  if (x % 2) < 1 then
    return 1
  end
  return 0
end
