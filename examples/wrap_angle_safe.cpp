// xylem:job xylem:math.wrap_angle_safe
// xylem:function wrap_angle_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double wrap_angle_safe_cpp(double a) {
    if (!std::isfinite(a)) {
        return NAN;
    }
    const double pi = 3.14159265358979323846;
    const double tau = 2.0 * pi;
    double r = std::fmod(a + pi, tau);
    if (r < 0.0) { r += tau; }
    return r - pi;
}
