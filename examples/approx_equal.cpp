// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_cpp
// xylem:signature int(double, double, double)
// xylem:returns optional_bool

#include <cmath>

extern "C" int approx_equal_cpp(double x, double y, double eps) {
    if (!std::isfinite(x) || !std::isfinite(y) || !std::isfinite(eps) || eps < 0.0) {
        return -1;
    }
    if (std::fabs(x - y) <= eps) { return 1; }
    return 0;
}
