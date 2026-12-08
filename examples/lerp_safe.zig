// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_zig

const std = @import("std");

export fn lerp_safe_zig(start: f64, end: f64, t: f64) f64 {
    if (!std.math.isFinite(start) or !std.math.isFinite(end) or !std.math.isFinite(t)) { return std.math.nan(f64); }
    return start + (end - start) * t;
}
