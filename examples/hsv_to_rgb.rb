# xylem:job xylem:render.hsv_to_rgb
# xylem:function hsv_to_rgb_rb

def hsv_to_rgb_rb(h, s, v)
  return [v, v, v] if s == 0
  h = (h % 1.0) * 6.0
  i = h.floor
  f = h - i
  p = v * (1.0 - s)
  q = v * (1.0 - s * f)
  t = v * (1.0 - s * (1.0 - f))
  return [v, t, p] if i == 0
  return [q, v, p] if i == 1
  return [p, v, t] if i == 2
  return [p, q, v] if i == 3
  return [t, p, v] if i == 4
  [v, p, q]
end
