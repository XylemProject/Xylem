// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double asin_deg_cpp(double x) {
    if (x < -1.0 || x > 1.0) { return NAN; }
    return std::asin(x) * (180.0 / std::acos(-1.0));
}
