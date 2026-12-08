// xylem:job xylem:math.trunc
// xylem:function trunc_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double trunc_cpp(double x) {
    if (!std::isfinite(x)) { return NAN; }
    return std::trunc(x);
}
