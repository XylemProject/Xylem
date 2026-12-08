// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double hypot_safe_cpp(double a, double b) {
    if (!std::isfinite(a) || !std::isfinite(b)) { return NAN; }
    return std::hypot(a, b);
}
