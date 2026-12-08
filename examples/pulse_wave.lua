-- xylem:job xylem:math.pulse_wave
-- xylem:function pulse_wave_lua

function pulse_wave_lua(x, duty)
  if duty <= 0 or duty >= 1 then
    return nil
  end
  if (x % 1) < duty then
    return 1
  end
  return 0
end
