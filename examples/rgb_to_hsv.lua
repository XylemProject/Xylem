-- xylem:job xylem:render.rgb_to_hsv
-- xylem:function rgb_to_hsv_lua

function rgb_to_hsv_lua(r, g, b)
  local high = math.max(r, g, b)
  local low = math.min(r, g, b)
  if high == low then
    return 0.0, 0.0, high
  end
  local d = high - low
  local s = d / high
  local h
  if high == r then
    h = ((g - b) / d) % 6.0
  elseif high == g then
    h = (b - r) / d + 2.0
  else
    h = (r - g) / d + 4.0
  end
  return h / 6.0, s, high
end
