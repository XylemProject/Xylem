// xylem:job xylem:math.min3
// xylem:function min3_cpp
// xylem:signature double(double, double, double)

extern "C" double min3_cpp(double x, double y, double z) {
    double m = (x <= y) ? x : y;
    return (m <= z) ? m : z;
}
