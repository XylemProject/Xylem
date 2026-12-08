// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double exp_decay_safe_cpp(double value, double rate, double t) {
    if (!std::isfinite(value) || !std::isfinite(rate) || !std::isfinite(t)) {
        return NAN;
    }
    if (t < 0.0) {
        return NAN;
    }
    return value * std::exp(-rate * t);
}
