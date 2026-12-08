// xylem:job xylem:math.ceil_to
// xylem:function ceil_to_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double ceil_to_cpp(double x, double step) {
    return std::floor((x + step - 1.0) / step) * step;
}
