// xylem:job xylem:math.hypot
// xylem:function hypot_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double hypot_cpp(double a, double b) {
    return std::hypot(a, b);
}
