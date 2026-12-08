// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double saturate_safe_cpp(double value) {
    if (!std::isfinite(value)) {
        return NAN;
    }
    if (value < 0.0) { return 0.0; }
    if (value > 1.0) { return 1.0; }
    return value;
}
