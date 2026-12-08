// xylem:job xylem:math.expo_out
// xylem:function expo_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double expo_out_cpp(double t) {
    if (t == 1.0) {
        return 1.0;
    }
    return 1.0 - std::pow(2.0, -10.0 * t);
}
