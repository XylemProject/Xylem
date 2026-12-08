// xylem:job xylem:math.le
// xylem:function le_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int le_cpp(double x, double y) {
    return (x <= y) ? 1 : 0;
}
