// xylem:job xylem:math.length_3d
// xylem:function length_3d_cpp
// xylem:signature double(double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double length_3d_cpp(double x, double y, double z) {
    return std::sqrt(x * x + y * y + z * z);
}
