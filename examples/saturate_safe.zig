// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_zig

const std = @import("std");

export fn saturate_safe_zig(value: f64) f64 {
    if (!std.math.isFinite(value)) {
        return std.math.nan(f64);
    }
    if (value < 0.0) { return 0.0; }
    if (value > 1.0) { return 1.0; }
    return value;
}
