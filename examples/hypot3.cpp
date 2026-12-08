// xylem:job xylem:math.hypot3
// xylem:function hypot3_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double hypot3_cpp(double a, double b, double c) {
    return std::sqrt(a * a + b * b + c * c);
}
