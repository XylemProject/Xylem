// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double acos_deg_cpp(double x) {
    if (x < -1.0 || x > 1.0) { return NAN; }
    return std::acos(x) * (180.0 / std::acos(-1.0));
}
