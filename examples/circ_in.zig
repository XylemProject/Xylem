// xylem:job xylem:math.circ_in
// xylem:function circ_in_zig

export fn circ_in_zig(t: f64) f64 {
    return 1.0 - @sqrt(1.0 - t);
}
