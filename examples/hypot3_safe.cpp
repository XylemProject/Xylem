// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double hypot3_safe_cpp(double a, double b, double c) {
    if (!std::isfinite(a) || !std::isfinite(b) || !std::isfinite(c)) {
        return NAN;
    }
    return std::sqrt(a * a + b * b + c * c);
}
