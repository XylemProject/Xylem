// xylem:job xylem:math.bias
// xylem:function bias_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double bias_cpp(double x, double bias) {
    return std::pow(x, std::log(bias) / std::log(0.5));
}
