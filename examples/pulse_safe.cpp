// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double pulse_safe_cpp(double x, double duty) {
    if (!std::isfinite(x) || !std::isfinite(duty)) {
        return NAN;
    }
    if (duty <= 0.0 || duty >= 1.0) {
        return NAN;
    }
    double r = std::fmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return r < duty ? 1.0 : 0.0;
}
