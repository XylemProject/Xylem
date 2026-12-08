// xylem:job xylem:math.pow
// xylem:function pow_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double pow_cpp(double x, double y) {
    return std::pow(x, y);
}
