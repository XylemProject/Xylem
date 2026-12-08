// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double rad_norm_cpp(double r) {
    const double tau = 6.28318530717958647692;
    double v = std::fmod(r, tau);
    if (v < 0.0) { v += tau; }
    return v;
}
