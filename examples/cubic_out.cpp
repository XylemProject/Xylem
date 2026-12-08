// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_cpp
// xylem:signature double(double)

extern "C" double cubic_out_cpp(double t) {
    double u = 1.0 - t;
    return 1.0 - u * u * u;
}
