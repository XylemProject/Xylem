-- xylem:job xylem:physics.apply_gravity
-- xylem:function apply_gravity_lua

function apply_gravity_lua(velocity_y, gravity, dt)
  return velocity_y + gravity * dt
end
