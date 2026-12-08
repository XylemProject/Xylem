// xylem:job xylem:math.round_to
// xylem:function round_to_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double round_to_cpp(double x, double step) {
    return std::floor((x + step / 2.0) / step) * step;
}
