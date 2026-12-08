// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sqrt_safe_cpp(double x) {
    if (x < 0.0) { return NAN; }
    return std::sqrt(x);
}
