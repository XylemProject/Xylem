# xylem:job xylem:math.pulse_wave
# xylem:function pulse_wave_rb

def pulse_wave_rb(x, duty)
  return nil if duty <= 0 || duty >= 1
  (x % 1) < duty ? 1 : 0
end
