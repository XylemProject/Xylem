// xylem:job xylem:math.lt
// xylem:function lt_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int lt_cpp(double x, double y) {
    return x < y ? 1 : 0;
}
