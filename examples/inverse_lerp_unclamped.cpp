// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double inverse_lerp_unclamped_cpp(double a, double b, double x) {
    if (a == b) {
        return NAN;
    }
    return (x - a) / (b - a);
}
