// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_zig

const std = @import("std");

const Hsv = extern struct { h: f64, s: f64, v: f64 };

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

export fn rgb_to_hsv_zig(r: f64, g: f64, b: f64) Hsv {
    // Python max(r, g, b) / min(r, g, b): keep the earliest unless a later one is strictly bigger/smaller.
    var high = r;
    if (g > high) high = g;
    if (b > high) high = b;
    var low = r;
    if (g < low) low = g;
    if (b < low) low = b;
    if (high == low) return .{ .h = 0.0, .s = 0.0, .v = high };
    const d = high - low;
    const s = d / high;
    var h: f64 = undefined;
    if (high == r) {
        h = pyFloorMod((g - b) / d, 6.0);
    } else if (high == g) {
        h = (b - r) / d + 2.0;
    } else {
        h = (r - g) / d + 4.0;
    }
    return .{ .h = h / 6.0, .s = s, .v = high };
}
