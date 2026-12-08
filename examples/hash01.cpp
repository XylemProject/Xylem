// xylem:job xylem:math.hash01
// xylem:function hash01_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double hash01_cpp(double x) {
    double r = std::fmod(x * 0.1031, 1.0);
    if (r < 0.0) {
        r += 1.0;
    }
    return std::fabs(r);
}
