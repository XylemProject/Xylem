// xylem:job xylem:math.sign
// xylem:function sign_zig

export fn sign_zig(value: i64) i64 {
    if (value < 0) {
        return -1;
    }
    if (value > 0) {
        return 1;
    }
    return 0;
}
