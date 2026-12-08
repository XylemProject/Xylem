// xylem:job xylem:math.ceil
// xylem:function ceil_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double ceil_cpp(double x) {
    return std::ceil(x);
}
