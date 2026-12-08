-- xylem:job xylem:math.step_unclamped
-- xylem:function step_unclamped_lua

function step_unclamped_lua(edge, x, width)
  if width <= 0 then
    return nil
  end
  return (x - edge) / width + 0.5
end
