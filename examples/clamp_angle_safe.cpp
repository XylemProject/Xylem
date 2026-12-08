// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

static double euclid_mod(double x, double period) {
    double r = std::fmod(x, period);
    if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
        r += period;
    }
    return r;
}

extern "C" double clamp_angle_safe_cpp(double a, double lo, double hi) {
    if (!std::isfinite(a) || !std::isfinite(lo) || !std::isfinite(hi)) {
        return NAN;
    }
    const double turn = 360.0;
    double span = euclid_mod(hi - lo, turn);
    double off = euclid_mod(a - lo, turn);
    if (off <= span) {
        return euclid_mod(lo + off, turn);
    }
    if (off - span <= turn - off) {
        return euclid_mod(hi, turn);
    }
    return euclid_mod(lo, turn);
}
