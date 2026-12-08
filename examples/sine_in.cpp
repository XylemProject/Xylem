// xylem:job xylem:math.sine_in
// xylem:function sine_in_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sine_in_cpp(double t) {
    return 1.0 - std::cos(t * std::acos(-1.0) / 2.0);
}
