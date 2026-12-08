// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double smooth_min_cpp(double a, double b, double k) {
    if (k <= 0.0) {
        return std::fmin(a, b);
    }
    double h = std::fmax(k - std::fabs(a - b), 0.0) / k;
    return std::fmin(a, b) - h * h * k * 0.25;
}
