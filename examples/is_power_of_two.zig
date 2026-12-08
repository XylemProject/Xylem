// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_zig

export fn is_power_of_two_zig(n: i32) bool {
    return n > 0 and (n & (n - 1)) == 0;
}
