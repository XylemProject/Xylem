// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_zig

const std = @import("std");

export fn saw_wave_safe_zig(x: f64) f64 {
    if (!std.math.isFinite(x)) {
        return std.math.nan(f64);
    }
    return x - @floor(x);
}
