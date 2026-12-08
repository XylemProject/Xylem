// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double pow_safe_cpp(double base, double exponent) {
    if (base < 0.0 && exponent != std::floor(exponent)) {
        return 0.0;
    }
    return std::pow(base, exponent);
}
