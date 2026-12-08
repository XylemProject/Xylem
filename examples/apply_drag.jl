# xylem:job xylem:physics.apply_drag
# xylem:function apply_drag_jl

apply_drag_jl(velocity, drag, dt) = velocity * (1 - drag * dt)
