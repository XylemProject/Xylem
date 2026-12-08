// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_cpp
// xylem:signature Vec2(double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

struct Vec2 { double x; double y; };

extern "C" Vec2 normalize_2d_cpp(double x, double y) {
    double length = std::sqrt(x * x + y * y);
    if (length == 0) {
        return Vec2{0.0, 0.0};
    }
    return Vec2{x / length, y / length};
}
