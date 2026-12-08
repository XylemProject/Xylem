// xylem:job xylem:math.saturate01
// xylem:function saturate01_cpp
// xylem:signature double(double)

extern "C" double saturate01_cpp(double x) {
    if (x < 0.0) { return 0.0; }
    if (x > 1.0) { return 1.0; }
    return x;
}
