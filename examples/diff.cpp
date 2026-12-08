// xylem:job xylem:math.diff
// xylem:function diff_cpp
// xylem:signature double(double, double)

extern "C" double diff_cpp(double x, double y) {
    if (x >= y) {
        return x - y;
    }
    return y - x;
}
