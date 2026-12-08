// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_zig

const Rgb = extern struct { r: f64, g: f64, b: f64 };

export fn lerp_color_rgb_zig(r1: f64, g1: f64, b1: f64, r2: f64, g2: f64, b2: f64, t: f64) Rgb {
    return .{ .r = r1 + (r2 - r1) * t, .g = g1 + (g2 - g1) * t, .b = b1 + (b2 - b1) * t };
}
