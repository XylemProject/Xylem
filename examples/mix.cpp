// xylem:job xylem:math.mix
// xylem:function mix_cpp
// xylem:signature double(double, double, double)

extern "C" double mix_cpp(double a, double b, double t) {
    return a + (b - a) * t;
}
