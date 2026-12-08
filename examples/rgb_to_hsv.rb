# xylem:job xylem:render.rgb_to_hsv
# xylem:function rgb_to_hsv_rb

def rgb_to_hsv_rb(r, g, b)
  high = r
  high = g if g > high
  high = b if b > high
  low = r
  low = g if g < low
  low = b if b < low
  return [0.0, 0.0, high] if high == low
  d = high - low
  s = d.fdiv(high)
  if high == r
    h = (g - b).fdiv(d) % 6.0
  elsif high == g
    h = (b - r).fdiv(d) + 2.0
  else
    h = (r - g).fdiv(d) + 4.0
  end
  [h / 6.0, s, high]
end
