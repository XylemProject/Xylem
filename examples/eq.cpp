// xylem:job xylem:math.eq
// xylem:function eq_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int eq_cpp(double x, double y) {
    return (x == y) ? 1 : 0;
}
