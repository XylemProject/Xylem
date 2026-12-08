// xylem:job xylem:math.median3
// xylem:function median3_cpp
// xylem:signature double(double, double, double)

extern "C" double median3_cpp(double x, double y, double z) {
    double t;
    if (x > y) { t = x; x = y; y = t; }
    if (y > z) { t = y; y = z; z = t; }
    if (x > y) { t = x; x = y; y = t; }
    return y;
}
