// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double angle_diff_cpp(double a, double b) {
    const double pi = 3.14159265358979323846;
    const double tau = 2.0 * pi;
    double r = std::fmod(b - a + pi, tau);
    if (r < 0.0) { r += tau; }
    return r - pi;
}
