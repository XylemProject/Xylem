// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_cpp
// xylem:signature double(double, double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double look_direction_2d_cpp(double from_x, double from_y, double to_x, double to_y) {
    return std::atan2(to_y - from_y, to_x - from_x);
}
