# xylem:job xylem:physics.apply_gravity
# xylem:function apply_gravity_jl

apply_gravity_jl(velocity_y, gravity, dt) = velocity_y + gravity * dt
