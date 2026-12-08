// xylem:job xylem:math.fract
// xylem:function fract_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double fract_cpp(double x) {
    return x - std::floor(x);
}
