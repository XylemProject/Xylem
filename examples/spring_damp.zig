// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_zig

const Vec2 = extern struct { current: f64, velocity: f64 };

export fn spring_damp_zig(current: f64, target: f64, velocity: f64, omega: f64, dt: f64) Vec2 {
    const x = omega * dt;
    const decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
    const change = current - target;
    const temp = (velocity + omega * change) * dt;
    const new_velocity = (velocity - omega * temp) * decay;
    const new_current = target + (change + temp) * decay;
    return .{ .current = new_current, .velocity = new_velocity };
}
