// xylem:job xylem:math.log10
// xylem:function log10_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log10_cpp(double x) {
    if (x <= 0.0) {
        return NAN;
    }
    return std::log10(x);
}
