// xylem:job xylem:math.manhattan
// xylem:function manhattan_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double manhattan_cpp(double x1, double y1, double x2, double y2) {
    return std::fabs(x2 - x1) + std::fabs(y2 - y1);
}
