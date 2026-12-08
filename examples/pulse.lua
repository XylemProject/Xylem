-- xylem:job xylem:math.pulse
-- xylem:function pulse_lua

function pulse_lua(x, low, high)
  if low <= x and x <= high then
    return 1
  end
  return 0
end
