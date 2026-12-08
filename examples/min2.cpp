// xylem:job xylem:math.min2
// xylem:function min2_cpp
// xylem:signature double(double, double)

extern "C" double min2_cpp(double x, double y) {
    return (x <= y) ? x : y;
}
