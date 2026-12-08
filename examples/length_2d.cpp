// xylem:job xylem:math.length_2d
// xylem:function length_2d_cpp
// xylem:signature double(double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double length_2d_cpp(double x, double y) {
    return std::sqrt(x * x + y * y);
}
