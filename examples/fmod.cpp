// xylem:job xylem:math.fmod
// xylem:function fmod_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double fmod_cpp(double x, double y) {
    if (!std::isfinite(x) || !std::isfinite(y) || y == 0.0) { return NAN; }
    return std::fmod(x, y);
}
