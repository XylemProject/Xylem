// xylem:job xylem:math.sinc
// xylem:function sinc_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sinc_cpp(double x) {
    if (!std::isfinite(x)) { return NAN; }
    if (x == 0.0) { return 1.0; }
    return std::sin(x) / x;
}
