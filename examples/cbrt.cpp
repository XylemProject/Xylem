// xylem:job xylem:math.cbrt
// xylem:function cbrt_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double cbrt_cpp(double x) {
    return std::copysign(std::pow(std::fabs(x), 1.0 / 3.0), x);
}
