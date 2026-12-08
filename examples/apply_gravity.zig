// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_zig

export fn apply_gravity_zig(velocity_y: f64, gravity: f64, dt: f64) f64 {
    return velocity_y + gravity * dt;
}
