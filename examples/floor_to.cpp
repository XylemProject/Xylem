// xylem:job xylem:math.floor_to
// xylem:function floor_to_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double floor_to_cpp(double x, double step) {
    return std::floor(x / step) * step;
}
