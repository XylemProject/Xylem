# xylem:job xylem:math.saw_wave_safe
# xylem:function saw_wave_safe_rb

def saw_wave_safe_rb(x)
  return nil unless x.finite?
  x - x.floor
end
