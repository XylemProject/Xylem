// xylem:job xylem:math.expo_in
// xylem:function expo_in_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double expo_in_cpp(double t) {
    if (t == 0.0) {
        return 0.0;
    }
    return std::pow(2.0, 10.0 * (t - 1.0));
}
