// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_zig

const std = @import("std");

export fn ray_aabb_zig(rx: f64, ry: f64, rdx: f64, rdy: f64, ax: f64, ay: f64, aw: f64, ah: f64) f64 {
    var t_min: f64 = 0.0;
    var t_max: f64 = std.math.inf(f64);
    if (rdx == 0) {
        if (rx < ax or rx > ax + aw) return -1.0;
    } else {
        var t1 = (ax - rx) / rdx;
        var t2 = (ax + aw - rx) / rdx;
        if (t1 > t2) {
            const tmp = t1;
            t1 = t2;
            t2 = tmp;
        }
        if (t1 > t_min) t_min = t1;
        if (t2 < t_max) t_max = t2;
        if (t_min > t_max) return -1.0;
    }
    if (rdy == 0) {
        if (ry < ay or ry > ay + ah) return -1.0;
    } else {
        var t1 = (ay - ry) / rdy;
        var t2 = (ay + ah - ry) / rdy;
        if (t1 > t2) {
            const tmp = t1;
            t1 = t2;
            t2 = tmp;
        }
        if (t1 > t_min) t_min = t1;
        if (t2 < t_max) t_max = t2;
        if (t_min > t_max) return -1.0;
    }
    return t_min;
}
