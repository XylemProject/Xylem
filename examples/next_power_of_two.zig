// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_zig

export fn next_power_of_two_zig(n: i32) i32 {
    var p: i32 = 1;
    while (p < n) p *= 2;
    return p;
}
