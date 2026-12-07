// xylem:job xylem:util.clamp
// xylem:function clamp_zig

export fn clamp_zig(value: i32, minimum: i32, maximum: i32) i32 {
    if (value < minimum) return minimum;
    if (value > maximum) return maximum;
    return value;
}
