// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double exp10_safe_cpp(double x) {
    if (!std::isfinite(x)) {
        return NAN;
    }
    double result = std::pow(10.0, x);
    if (!std::isfinite(result)) {
        return NAN;
    }
    return result;
}
