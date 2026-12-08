-- xylem:job xylem:physics.apply_drag
-- xylem:function apply_drag_lua

function apply_drag_lua(velocity, drag, dt)
  return velocity * (1 - drag * dt)
end
