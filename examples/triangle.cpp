// xylem:job xylem:math.triangle
// xylem:function triangle_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double triangle_cpp(double x) {
    double r = std::fmod(x, 2.0);
    if (r < 0.0) { r += 2.0; }
    return std::fabs(r - 1.0);
}
