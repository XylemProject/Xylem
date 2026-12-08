// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double elastic_out_cpp(double t) {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    return std::pow(2.0, -10.0 * t) * std::sqrt(t * 10.0 - 0.75) + 1.0;
}
