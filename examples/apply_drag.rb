# xylem:job xylem:physics.apply_drag
# xylem:function apply_drag_rb

def apply_drag_rb(velocity, drag, dt)
  velocity * (1 - drag * dt)
end
