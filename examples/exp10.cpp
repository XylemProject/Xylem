// xylem:job xylem:math.exp10
// xylem:function exp10_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double exp10_cpp(double x) {
    return std::pow(10.0, x);
}
