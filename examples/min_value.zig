// xylem:job xylem:math.min_value
// xylem:function min_value_zig

export fn min_value_zig(left: i64, right: i64) i64 {
    if (left < right) {
        return left;
    }
    return right;
}
