// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_zig

const Vec2 = extern struct { current: f64, velocity: f64 };

export fn spring_damper_zig(current: f64, target: f64, velocity: f64, k: f64, damping: f64, dt: f64) Vec2 {
    const accel = k * (target - current) - damping * velocity;
    const new_velocity = velocity + accel * dt;
    const new_current = current + new_velocity * dt;
    return .{ .current = new_current, .velocity = new_velocity };
}
