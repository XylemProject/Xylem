// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double sin_deg_cpp(double d) {
    return std::sin(d * (std::acos(-1.0) / 180.0));
}
