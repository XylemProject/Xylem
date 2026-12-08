// xylem:job xylem:math.exp
// xylem:function exp_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double exp_cpp(double x) {
    return std::exp(x);
}
