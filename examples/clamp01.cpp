// xylem:job xylem:math.clamp01
// xylem:function clamp01_cpp
// xylem:signature double(double)

extern "C" double clamp01_cpp(double x) {
    if (x < 0.0) { return 0.0; }
    if (x > 1.0) { return 1.0; }
    return x;
}
