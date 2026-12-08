// xylem:job xylem:math.log1p
// xylem:function log1p_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log1p_cpp(double x) {
    if (!std::isfinite(x) || x <= -1.0) { return NAN; }
    return std::log1p(x);
}
