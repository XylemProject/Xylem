-- xylem:job xylem:math.square_wave_1
-- xylem:function square_wave_1_lua

function square_wave_1_lua(x)
  if (x % 1) < 0.5 then
    return 1
  end
  return 0
end
