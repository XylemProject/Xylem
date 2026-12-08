// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_cpp
// xylem:signature int(double, double, double, double, double)
// xylem:returns optional_bool

extern "C" int point_in_circle_cpp(double px, double py, double cx, double cy, double cr) {
    double dx = px - cx;
    double dy = py - cy;
    return dx * dx + dy * dy <= cr * cr ? 1 : 0;
}
