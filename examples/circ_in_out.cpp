// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double circ_in_out_cpp(double t) {
    if (t < 0.5) {
        return 0.5 * (1.0 - std::sqrt(1.0 - 2.0 * t));
    }
    return 0.5 * (std::sqrt(2.0 * t - 1.0) + 1.0);
}
