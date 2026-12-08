// xylem:job xylem:math.square_wave
// xylem:function square_wave_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double square_wave_cpp(double x) {
    double r = std::fmod(x, 2.0);
    if (r < 0.0) { r += 2.0; }
    return r < 1.0 ? 1.0 : 0.0;
}
