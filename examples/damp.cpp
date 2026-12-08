// xylem:job xylem:math.damp
// xylem:function damp_cpp
// xylem:signature double(double, double, double, double)

#include <cmath>

extern "C" double damp_cpp(double current, double target, double rate, double dt) {
    return current + (target - current) * (1.0 - std::exp(-rate * dt));
}
