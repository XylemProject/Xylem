// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double wrap_180_cpp(double d) {
    double r = std::fmod(d, 360.0);
    if (r < 0.0) { r += 360.0; }
    if (r > 180.0) { r -= 360.0; }
    return r;
}
