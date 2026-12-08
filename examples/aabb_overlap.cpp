// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_cpp
// xylem:signature int(double, double, double, double, double, double, double, double)
// xylem:returns optional_bool

extern "C" int aabb_overlap_cpp(double ax, double ay, double aw, double ah, double bx, double by, double bw, double bh) {
    return (ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by) ? 1 : 0;
}
