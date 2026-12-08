// xylem:job xylem:math.dist
// xylem:function dist_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double dist_cpp(double x1, double y1, double x2, double y2) {
    return std::hypot(x2 - x1, y2 - y1);
}
