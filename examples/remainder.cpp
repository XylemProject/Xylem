// xylem:job xylem:math.remainder
// xylem:function remainder_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double remainder_cpp(double x, double y) {
    if (!std::isfinite(x) || !std::isfinite(y) || y == 0.0) { return NAN; }
    return std::remainder(x, y);
}
