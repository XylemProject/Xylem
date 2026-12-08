// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double damp_safe_cpp(double current, double target, double rate, double dt) {
    if (!std::isfinite(current) || !std::isfinite(target) || !std::isfinite(rate) || !std::isfinite(dt)) {
        return NAN;
    }
    if (dt <= 0.0) {
        return NAN;
    }
    return current + (target - current) * (1.0 - std::exp(-rate * dt));
}
