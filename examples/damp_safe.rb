# xylem:job xylem:math.damp_safe
# xylem:function damp_safe_rb

def damp_safe_rb(current, target, rate, dt)
  return nil unless current.finite? && target.finite? && rate.finite? && dt.finite?
  return nil if dt <= 0
  current + (target - current) * (1 - Math.exp(-rate * dt))
end
