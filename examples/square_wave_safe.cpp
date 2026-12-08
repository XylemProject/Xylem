// xylem:job xylem:math.square_wave_safe
// xylem:function square_wave_safe_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double square_wave_safe_cpp(double x) {
    if (!std::isfinite(x)) {
        return NAN;
    }
    double r = std::fmod(x, 2.0);
    if (r < 0.0) { r += 2.0; }
    return r < 1.0 ? 1.0 : 0.0;
}
