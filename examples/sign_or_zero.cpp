// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_cpp
// xylem:signature double(double)

extern "C" double sign_or_zero_cpp(double x) {
    if (x < 0.0) { return -1.0; }
    if (x > 0.0) { return 1.0; }
    return 0.0;
}
