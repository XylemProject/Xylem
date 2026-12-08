// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log2_safe_cpp(double x) {
    if (!std::isfinite(x) || x <= 0.0) { return NAN; }
    return std::log2(x);
}
