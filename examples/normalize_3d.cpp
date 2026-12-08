// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_cpp
// xylem:signature Vec3(double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

struct Vec3 { double x; double y; double z; };

extern "C" Vec3 normalize_3d_cpp(double x, double y, double z) {
    double length = std::sqrt(x * x + y * y + z * z);
    if (length == 0) {
        return Vec3{0.0, 0.0, 0.0};
    }
    return Vec3{x / length, y / length, z / length};
}
