# xylem:job xylem:math.approach
# xylem:function approach_rb

def approach_rb(current, target, step)
  step = -step if step < 0
  if current < target
    next_value = current + step
    return target if next_value > target
    return next_value
  end
  next_value = current - step
  return target if next_value < target
  next_value
end
