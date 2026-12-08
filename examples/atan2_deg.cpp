// xylem:job xylem:math.atan2_deg
// xylem:function atan2_deg_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double atan2_deg_cpp(double y, double x) {
    double r = std::atan2(y, x) * (180.0 / std::acos(-1.0));
    if (r <= -180.0) { r += 360.0; }
    return r;
}
