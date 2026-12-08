// xylem:job xylem:math.floor
// xylem:function floor_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double floor_cpp(double x) {
    return std::floor(x);
}
