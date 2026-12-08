// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double smooth_max_cpp(double a, double b, double k) {
    if (k <= 0.0) {
        return std::fmax(a, b);
    }
    double h = std::fmax(k - std::fabs(a - b), 0.0) / k;
    return std::fmax(a, b) + h * h * k * 0.25;
}
