// xylem:job xylem:math.snap
// xylem:function snap_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double snap_cpp(double x, double step) {
    return std::floor((x + step / 2.0) / step) * step;
}
