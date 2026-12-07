-- xylem:job xylem:math.lerp
-- xylem:function lerp_lua

function lerp_lua(start, stop, t)
  return start + (stop - start) * t
end
