// xylem:job xylem:math.degrees
// xylem:function degrees_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double degrees_cpp(double r) {
    return r * (180.0 / std::acos(-1.0));
}
