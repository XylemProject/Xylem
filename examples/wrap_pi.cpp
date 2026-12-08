// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double wrap_pi_cpp(double a) {
    const double pi = 3.14159265358979323846;
    const double tau = 2.0 * pi;
    double r = std::fmod(a, tau);
    if (r < 0.0) { r += tau; }
    if (r > pi) { r -= tau; }
    return r;
}
