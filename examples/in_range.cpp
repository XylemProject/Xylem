// xylem:job xylem:math.in_range
// xylem:function in_range_cpp
// xylem:signature int(double, double, double)
// xylem:returns optional_bool

extern "C" int in_range_cpp(double x, double low, double high) {
    return (low <= x && x <= high) ? 1 : 0;
}
