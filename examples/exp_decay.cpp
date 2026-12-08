// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_cpp
// xylem:signature double(double, double, double)

#include <cmath>

extern "C" double exp_decay_cpp(double value, double rate, double t) {
    return value * std::exp(-rate * t);
}
