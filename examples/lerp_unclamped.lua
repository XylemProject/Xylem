-- xylem:job xylem:math.lerp_unclamped
-- xylem:function lerp_unclamped_lua

function lerp_unclamped_lua(a, b, t)
  return a + (b - a) * t
end
