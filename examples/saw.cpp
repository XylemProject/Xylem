// xylem:job xylem:math.saw
// xylem:function saw_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double saw_cpp(double x) {
    double r = std::fmod(x, 1.0);
    if (r < 0.0) { r += 1.0; }
    return r;
}
