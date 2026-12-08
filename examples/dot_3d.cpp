// xylem:job xylem:math.dot_3d
// xylem:function dot_3d_cpp
// xylem:signature double(double, double, double, double, double, double)

extern "C" double dot_3d_cpp(double x1, double y1, double z1, double x2, double y2, double z2) {
    return x1 * x2 + y1 * y2 + z1 * z2;
}
