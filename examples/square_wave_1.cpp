// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double square_wave_1_cpp(double x) {
    double r = std::fmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return r < 0.5 ? 1.0 : 0.0;
}
