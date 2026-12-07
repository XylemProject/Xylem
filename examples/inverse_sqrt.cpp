// xylem:job xylem:math.inverse_sqrt
// xylem:function inverse_sqrt_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double inverse_sqrt_cpp(double x) {
    return 1.0 / std::sqrt(x);
}
