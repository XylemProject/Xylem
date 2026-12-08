// xylem:job xylem:math.triangle_wave
// xylem:function triangle_wave_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double triangle_wave_cpp(double x) {
    double r = std::fmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return 1.0 - std::fabs(2.0 * r - 1.0);
}
