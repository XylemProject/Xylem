// xylem:job xylem:math.expm1
// xylem:function expm1_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double expm1_cpp(double x) {
    if (!std::isfinite(x)) { return NAN; }
    return std::expm1(x);
}
