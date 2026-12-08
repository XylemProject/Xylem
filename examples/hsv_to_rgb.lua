-- xylem:job xylem:render.hsv_to_rgb
-- xylem:function hsv_to_rgb_lua

function hsv_to_rgb_lua(h, s, v)
  if s == 0 then
    return v, v, v
  end
  -- Lua's % on floats is floor-mod, the same as Python's.
  h = (h % 1.0) * 6.0
  local i = math.floor(h)
  local f = h - i
  local p = v * (1.0 - s)
  local q = v * (1.0 - s * f)
  local t = v * (1.0 - s * (1.0 - f))
  if i == 0 then
    return v, t, p
  end
  if i == 1 then
    return q, v, p
  end
  if i == 2 then
    return p, v, t
  end
  if i == 3 then
    return p, q, v
  end
  if i == 4 then
    return t, p, v
  end
  return v, p, q
end
