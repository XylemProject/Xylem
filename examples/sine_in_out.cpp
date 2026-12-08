// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sine_in_out_cpp(double t) {
    return 0.5 * (1.0 - std::cos(std::acos(-1.0) * t));
}
