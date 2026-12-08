// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double mix_safe_cpp(double a, double b, double t) {
    if (!std::isfinite(a) || !std::isfinite(b) || !std::isfinite(t)) {
        return NAN;
    }
    return a + (b - a) * t;
}
