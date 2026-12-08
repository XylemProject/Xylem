// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_cpp
// xylem:signature double(double, double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double angle_between_2d_cpp(double x1, double y1, double x2, double y2) {
    return std::atan2(std::fabs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
}
