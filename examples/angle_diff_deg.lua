-- xylem:job xylem:math.angle_diff_deg
-- xylem:function angle_diff_deg_lua

function angle_diff_deg_lua(a, b)
  local d = (b - a + 180) % 360 - 180
  if d == -180 then
    d = 180
  end
  return d
end
