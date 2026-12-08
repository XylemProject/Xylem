// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double cbrt_safe_cpp(double x) {
    if (!std::isfinite(x)) {
        return NAN;
    }
    return std::copysign(std::pow(std::fabs(x), 1.0 / 3.0), x);
}
