# xylem:job xylem:physics.apply_gravity
# xylem:function apply_gravity_rb

def apply_gravity_rb(velocity_y, gravity, dt)
  velocity_y + gravity * dt
end
