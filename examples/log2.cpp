// xylem:job xylem:math.log2
// xylem:function log2_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log2_cpp(double x) {
    if (x <= 0.0) {
        return NAN;
    }
    return std::log2(x);
}
