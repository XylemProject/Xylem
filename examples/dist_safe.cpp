// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double dist_safe_cpp(double x1, double y1, double x2, double y2) {
    if (!std::isfinite(x1) || !std::isfinite(y1) || !std::isfinite(x2) || !std::isfinite(y2)) {
        return NAN;
    }
    return std::hypot(x2 - x1, y2 - y1);
}
