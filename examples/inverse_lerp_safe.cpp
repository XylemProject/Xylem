// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double inverse_lerp_safe_cpp(double a, double b, double x) {
    if (!std::isfinite(a) || !std::isfinite(b) || !std::isfinite(x) || a == b) {
        return NAN;
    }
    return (x - a) / (b - a);
}
