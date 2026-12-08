// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double wrap_value_cpp(double value, double low, double high) {
    double span = high - low;
    if (span == 0.0) {
        return low;
    }
    double offset = value - low;
    double r = std::fmod(offset, span);
    if ((r < 0.0 && span > 0.0) || (r > 0.0 && span < 0.0)) {
        r += span;
    }
    return low + r;
}
