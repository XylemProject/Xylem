// xylem:job xylem:math.bounce
// xylem:function bounce_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double bounce_cpp(double x) {
    double r = std::fmod(x, 2.0);
    if (r < 0.0) { r += 2.0; }
    return 1.0 - std::fabs(r - 1.0);
}
