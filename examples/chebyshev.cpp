// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double chebyshev_cpp(double x1, double y1, double x2, double y2) {
    double dx = std::fabs(x2 - x1);
    double dy = std::fabs(y2 - y1);
    return dx > dy ? dx : dy;
}
