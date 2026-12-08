# xylem:job xylem:math.map_range
# xylem:function map_range_rb

def map_range_rb(value, in_min, in_max, out_min, out_max)
  return out_min if in_max == in_min
  t = (value - in_min).fdiv(in_max - in_min)
  out_min + (out_max - out_min) * t
end
