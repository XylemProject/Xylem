// xylem:job xylem:math.quantize
// xylem:function quantize_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double quantize_cpp(double x, double step) {
    return std::floor(x / step) * step;
}
