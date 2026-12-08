// xylem:job xylem:math.log_safe
// xylem:function log_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log_safe_cpp(double x) {
    if (!std::isfinite(x) || x <= 0.0) { return NAN; }
    return std::log(x);
}
