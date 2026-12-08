// xylem:job xylem:math.wrap_positive
// xylem:function wrap_positive_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double wrap_positive_cpp(double x, double period) {
    double r = std::fmod(x, period);
    if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
        r += period;
    }
    return r;
}
