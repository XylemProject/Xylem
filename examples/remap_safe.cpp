// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_cpp
// xylem:signature double(double, double, double, double, double)

#include <cmath>

extern "C" double remap_safe_cpp(double x, double in_min, double in_max, double out_min, double out_max) {
    if (!std::isfinite(x) || !std::isfinite(in_min) || !std::isfinite(in_max) || !std::isfinite(out_min) || !std::isfinite(out_max)) {
        return NAN;
    }
    if (in_min == in_max) { return NAN; }
    return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}
