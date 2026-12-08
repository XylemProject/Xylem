# xylem:job xylem:math.wrap_value
# xylem:function wrap_value_rb

def wrap_value_rb(value, low, high)
  span = high - low
  return low if span == 0
  offset = value - low
  low + (offset % span)
end
