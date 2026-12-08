-- xylem:job xylem:math.fade
-- xylem:function fade_lua

function fade_lua(t)
  return t * t * t * (t * (t * 6 - 15) + 10)
end
