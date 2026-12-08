// xylem:job xylem:math.pingpong
// xylem:function pingpong_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double pingpong_cpp(double x, double length) {
    double period = 2.0 * length;
    double r = std::fmod(x, period);
    if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
        r += period;
    }
    return std::fabs(r - length);
}
