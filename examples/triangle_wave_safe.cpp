// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double triangle_wave_safe_cpp(double x) {
    double r;
    if (!std::isfinite(x)) { return NAN; }
    r = std::fmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return 1.0 - std::fabs(2.0 * r - 1.0);
}
