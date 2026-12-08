// xylem:job xylem:math.log
// xylem:function log_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double log_cpp(double x) {
    if (x <= 0.0) {
        return NAN;
    }
    return std::log(x);
}
