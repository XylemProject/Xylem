// xylem:job xylem:math.nonzero
// xylem:function nonzero_cpp
// xylem:signature int(double)
// xylem:returns optional_bool

extern "C" int nonzero_cpp(double x) {
    return (x != 0.0) ? 1 : 0;
}
