// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double elastic_in_cpp(double t) {
    if (t == 0.0) {
        return 0.0;
    }
    if (t == 1.0) {
        return 1.0;
    }
    return -std::pow(2.0, 10.0 * t - 10.0) * std::sqrt(t * 10.0 - 10.75);
}
