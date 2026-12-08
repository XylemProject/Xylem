# xylem:job xylem:math.pulse_safe
# xylem:function pulse_safe_rb

def pulse_safe_rb(x, duty)
  return nil unless x.finite? && duty.finite?
  return nil if duty <= 0 || duty >= 1
  (x % 1) < duty ? 1 : 0
end
