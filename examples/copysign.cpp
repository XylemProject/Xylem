// xylem:job xylem:math.copysign
// xylem:function copysign_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double copysign_cpp(double x, double y) {
    if (!std::isfinite(x) || !std::isfinite(y)) { return NAN; }
    if (y < 0.0) { return -std::fabs(x); }
    return std::fabs(x);
}
