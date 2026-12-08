// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double bias_safe_cpp(double x, double bias) {
    if (!std::isfinite(x) || !std::isfinite(bias)) {
        return NAN;
    }
    return std::pow(x, std::log(bias) / std::log(0.5));
}
