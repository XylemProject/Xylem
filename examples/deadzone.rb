# xylem:job xylem:math.deadzone
# xylem:function deadzone_rb

def deadzone_rb(value, threshold)
  threshold = -threshold if threshold < 0
  if value < 0
    return 0 if -value <= threshold
    return value
  end
  return 0 if value <= threshold
  value
end
