// xylem:job xylem:math.hypot4
// xylem:function hypot4_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double hypot4_cpp(double a, double b, double c, double d) {
    return std::sqrt(a * a + b * b + c * c + d * d);
}
