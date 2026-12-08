// xylem:job xylem:math.ge
// xylem:function ge_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int ge_cpp(double x, double y) {
    return (x >= y) ? 1 : 0;
}
