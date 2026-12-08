// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double saw_wave_safe_cpp(double x) {
    if (!std::isfinite(x)) {
        return NAN;
    }
    return x - std::floor(x);
}
