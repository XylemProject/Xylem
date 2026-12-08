// xylem:job xylem:math.max_value
// xylem:function max_value_zig

export fn max_value_zig(left: i64, right: i64) i64 {
    if (left > right) {
        return left;
    }
    return right;
}
