# xylem:job xylem:util.clamp
# xylem:function clamp_rb

def clamp_rb(value, minimum, maximum)
  return minimum if value < minimum
  return maximum if value > maximum
  value
end
