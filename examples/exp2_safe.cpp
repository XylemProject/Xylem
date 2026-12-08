// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double exp2_safe_cpp(double x) {
    if (!std::isfinite(x)) {
        return NAN;
    }
    double result = std::exp2(x);
    if (!std::isfinite(result)) {
        return NAN;
    }
    return result;
}
