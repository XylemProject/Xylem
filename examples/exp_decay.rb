# xylem:job xylem:math.exp_decay
# xylem:function exp_decay_rb

def exp_decay_rb(value, rate, t)
  value * Math.exp(-rate * t)
end
