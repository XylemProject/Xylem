// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_cpp
// xylem:signature int(double, double, double, double, double, double)
// xylem:returns optional_bool

extern "C" int point_in_aabb_cpp(double px, double py, double ax, double ay, double aw, double ah) {
    return (ax <= px && px <= ax + aw && ay <= py && py <= ay + ah) ? 1 : 0;
}
