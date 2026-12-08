// xylem:job xylem:math.mod
// xylem:function mod_cpp
// xylem:signature double(double, double)

#include <cmath>

extern "C" double mod_cpp(double x, double y) {
    double r = std::fmod(x, y);
    if ((r < 0.0 && y > 0.0) || (r > 0.0 && y < 0.0)) {
        r += y;
    }
    return r;
}
