// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log10_safe_cpp(double x) {
    if (!std::isfinite(x) || x <= 0.0) { return NAN; }
    return std::log10(x);
}
