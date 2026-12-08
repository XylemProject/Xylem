// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double hypot_deg_cpp(double a, double b) {
    const double rad2deg = 180.0 / 3.14159265358979323846;
    double h = std::hypot(a, b);
    if (h == 0.0) {
        return NAN;
    }
    return std::asin(a / h) * rad2deg;
}
