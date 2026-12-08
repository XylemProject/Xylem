// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double smootherstep_safe_cpp(double edge0, double edge1, double x) {
    if (!std::isfinite(edge0) || !std::isfinite(edge1) || !std::isfinite(x)) { return NAN; }
    if (edge0 == edge1) { return NAN; }
    double t = (x - edge0) / (edge1 - edge0);
    if (t < 0.0) { return 0.0; }
    if (t > 1.0) { return 1.0; }
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
