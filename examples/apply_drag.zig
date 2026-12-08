// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_zig

export fn apply_drag_zig(velocity: f64, drag: f64, dt: f64) f64 {
    return velocity * (1.0 - drag * dt);
}
