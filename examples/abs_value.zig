// xylem:job xylem:math.abs_value
// xylem:function abs_value_zig

export fn abs_value_zig(value: i64) i64 {
    if (value < 0) {
        return -value;
    }
    return value;
}
