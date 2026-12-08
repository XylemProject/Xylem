// xylem:job xylem:math.noise01
// xylem:function noise01_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double noise01_cpp(double x) {
    double r = std::fmod(x * 12.9898, 1.0);
    if (r < 0.0) {
        r += 1.0;
    }
    return std::fabs(r);
}
