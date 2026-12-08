// xylem:job xylem:math.max2
// xylem:function max2_cpp
// xylem:signature double(double, double)

extern "C" double max2_cpp(double x, double y) {
    return (x >= y) ? x : y;
}
