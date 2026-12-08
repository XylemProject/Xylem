// xylem:job xylem:math.sine_out
// xylem:function sine_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sine_out_cpp(double t) {
    return std::sin(t * std::acos(-1.0) / 2.0);
}
