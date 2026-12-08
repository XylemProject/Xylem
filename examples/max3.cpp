// xylem:job xylem:math.max3
// xylem:function max3_cpp
// xylem:signature double(double, double, double)

extern "C" double max3_cpp(double x, double y, double z) {
    double m = (x >= y) ? x : y;
    return (m >= z) ? m : z;
}
