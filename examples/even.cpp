// xylem:job xylem:math.even
// xylem:function even_cpp
// xylem:signature int(double)
// xylem:returns optional_bool

#include <cmath>

extern "C" int even_cpp(double x) {
    double r = std::fmod(x, 2.0);
    if (r < 0.0) {
        r += 2.0;
    }
    return (r == 0.0) ? 1 : 0;
}
