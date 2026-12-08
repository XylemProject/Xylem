// xylem:job xylem:math.sqrt
// xylem:function sqrt_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sqrt_cpp(double x) {
    return std::sqrt(x);
}
