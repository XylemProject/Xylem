// xylem:job xylem:math.dot_2d
// xylem:function dot_2d_cpp
// xylem:signature double(double, double, double, double)

extern "C" double dot_2d_cpp(double x1, double y1, double x2, double y2) {
    return x1 * x2 + y1 * y2;
}
