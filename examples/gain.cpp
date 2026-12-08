// xylem:job xylem:math.gain
// xylem:function gain_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double gain_cpp(double x) {
    if (x < 0.5) {
        return 0.5 * std::sqrt(2.0 * x);
    }
    return 1.0 - 0.5 * std::sqrt(2.0 * (1.0 - x));
}
