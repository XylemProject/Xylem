// xylem:job xylem:math.clamp11
// xylem:function clamp11_cpp
// xylem:signature double(double)

extern "C" double clamp11_cpp(double x) {
    if (x < -1.0) { return -1.0; }
    if (x > 1.0) { return 1.0; }
    return x;
}
