// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double expo_in_out_cpp(double t) {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    if (t < 0.5) {
        return 0.5 * std::pow(2.0, 20.0 * t - 10.0);
    }
    return 1.0 - 0.5 * std::pow(2.0, -20.0 * t + 10.0);
}
