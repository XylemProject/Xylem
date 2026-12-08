# xylem:job xylem:math.exp_decay_safe
# xylem:function exp_decay_safe_rb

def exp_decay_safe_rb(value, rate, t)
  return nil unless value.finite? && rate.finite? && t.finite?
  return nil if t < 0
  value * Math.exp(-rate * t)
end
