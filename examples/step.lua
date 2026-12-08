-- xylem:job xylem:math.step
-- xylem:function step_lua

function step_lua(edge, x)
  if x < edge then
    return 0
  end
  return 1
end
