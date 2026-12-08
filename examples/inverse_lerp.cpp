// xylem:job xylem:math.inverse_lerp
// xylem:function inverse_lerp_cpp
// xylem:signature double(double, double, double)

extern "C" double inverse_lerp_cpp(double a, double b, double x) {
    return (x - a) / (b - a);
}
