// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double atan_deg_cpp(double x) {
    if (!std::isfinite(x)) { return NAN; }
    return std::atan(x) * (180.0 / std::acos(-1.0));
}
