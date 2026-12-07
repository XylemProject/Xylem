// xylem:job xylem:math.positive
// xylem:function positive_cpp
// xylem:signature int(double)
// xylem:returns optional_bool

extern "C" int positive_cpp(double x) {
    return x > 0 ? 1 : 0;
}
