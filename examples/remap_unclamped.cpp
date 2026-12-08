// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_cpp
// xylem:signature double(double, double, double, double, double)

#include <cmath>

extern "C" double remap_unclamped_cpp(double x, double in_min, double in_max, double out_min, double out_max) {
    if (in_min == in_max) {
        return NAN;
    }
    return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
}
