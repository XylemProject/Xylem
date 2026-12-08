// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double tan_deg_cpp(double d) {
    double r = std::fmod(d, 180.0);
    if (r < 0.0) { r += 180.0; }
    if (r == 90.0) { return NAN; }
    return std::tan(d * (std::acos(-1.0) / 180.0));
}
