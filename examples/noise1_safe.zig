// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_zig

const std = @import("std");

export fn noise1_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) return std.math.nan(f64);
    const i = @floor(x);
    const f = x - i;
    const ii: i64 = @intFromFloat(i);
    const a_raw: i64 = (ii *% 1103515245 +% 12345) & 0x7FFFFFFF;
    const b_raw: i64 = ((ii +% 1) *% 1103515245 +% 12345) & 0x7FFFFFFF;
    const a = @as(f64, @floatFromInt(a_raw)) / @as(f64, 0x7FFFFFFF);
    const b = @as(f64, @floatFromInt(b_raw)) / @as(f64, 0x7FFFFFFF);
    const u = f * f * (3.0 - 2.0 * f);
    return a + (b - a) * u;
}
