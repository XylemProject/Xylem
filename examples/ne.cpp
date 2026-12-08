// xylem:job xylem:math.ne
// xylem:function ne_cpp
// xylem:signature int(double, double)
// xylem:returns optional_bool

extern "C" int ne_cpp(double x, double y) {
    return (x != y) ? 1 : 0;
}
