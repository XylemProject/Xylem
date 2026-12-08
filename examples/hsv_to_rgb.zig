// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_zig

const std = @import("std");

const Rgb = extern struct { r: f64, g: f64, b: f64 };

// Python's float a % b (floor-mod: the result takes b's sign).
fn pyFloorMod(a: f64, b: f64) f64 {
    var m = @rem(a, b);
    if (m != 0) {
        if ((b < 0) != (m < 0)) m += b;
    } else {
        m = std.math.copysign(@as(f64, 0.0), b);
    }
    return m;
}

export fn hsv_to_rgb_zig(h: f64, s: f64, v: f64) Rgb {
    if (s == 0) return .{ .r = v, .g = v, .b = v };
    const hh = pyFloorMod(h, 1.0) * 6.0;
    const i = @floor(hh);
    const f = hh - i;
    const p = v * (1.0 - s);
    const q = v * (1.0 - s * f);
    const t = v * (1.0 - s * (1.0 - f));
    if (i == 0) return .{ .r = v, .g = t, .b = p };
    if (i == 1) return .{ .r = q, .g = v, .b = p };
    if (i == 2) return .{ .r = p, .g = v, .b = t };
    if (i == 3) return .{ .r = p, .g = q, .b = v };
    if (i == 4) return .{ .r = t, .g = p, .b = v };
    return .{ .r = v, .g = p, .b = q };
}
