// xylem:job xylem:math.exp2
// xylem:function exp2_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double exp2_cpp(double x) {
    return std::exp2(x);
}
