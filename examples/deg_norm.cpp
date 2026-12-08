// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double deg_norm_cpp(double d) {
    double r = std::fmod(d, 360.0);
    if (r < 0.0) { r += 360.0; }
    return r;
}
