// xylem:job xylem:math.cross_2d
// xylem:function cross_2d_cpp
// xylem:signature double(double, double, double, double)

extern "C" double cross_2d_cpp(double x1, double y1, double x2, double y2) {
    return x1 * y2 - y1 * x2;
}
