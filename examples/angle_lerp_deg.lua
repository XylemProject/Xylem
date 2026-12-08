-- xylem:job xylem:math.angle_lerp_deg
-- xylem:function angle_lerp_deg_lua

function angle_lerp_deg_lua(a, b, t)
  local diff = (b - a + 180) % 360 - 180
  return (a + diff * t) % 360
end
