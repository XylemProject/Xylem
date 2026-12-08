# xylem:job xylem:math.damp
# xylem:function damp_rb

def damp_rb(current, target, rate, dt)
  current + (target - current) * (1 - Math.exp(-rate * dt))
end
