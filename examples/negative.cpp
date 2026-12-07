// xylem:job xylem:math.negative
// xylem:function negative_cpp
// xylem:signature int(double)
// xylem:returns optional_bool

extern "C" int negative_cpp(double x) {
    return x < 0 ? 1 : 0;
}
