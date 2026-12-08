// xylem:job xylem:math.zero
// xylem:function zero_cpp
// xylem:signature int(double)
// xylem:returns optional_bool

extern "C" int zero_cpp(double x) {
    return (x == 0.0) ? 1 : 0;
}
