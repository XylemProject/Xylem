// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double lerp_safe_cpp(double start, double end, double t) {
    if (!std::isfinite(start) || !std::isfinite(end) || !std::isfinite(t)) { return NAN; }
    return start + (end - start) * t;
}
