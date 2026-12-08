// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_cpp
// xylem:signature double(double, double, double)

extern "C" double lerp_unclamped_cpp(double a, double b, double t) {
    return a + (b - a) * t;
}
