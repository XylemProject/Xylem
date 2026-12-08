// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double wrap_degrees_safe_cpp(double d) {
    double r;
    if (!std::isfinite(d)) { return NAN; }
    r = std::fmod(d + 180.0, 360.0);
    if (r < 0.0) { r += 360.0; }
    return r - 180.0;
}
