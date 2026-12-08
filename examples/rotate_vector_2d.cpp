// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_cpp
// xylem:signature Vec2(double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

struct Vec2 { double x; double y; };

extern "C" Vec2 rotate_vector_2d_cpp(double vx, double vy, double angle_radians) {
    double c = std::cos(angle_radians);
    double s = std::sin(angle_radians);
    return Vec2{vx * c - vy * s, vx * s + vy * c};
}
