// xylem:job xylem:math.radians
// xylem:function radians_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double radians_cpp(double d) {
    return d * (std::acos(-1.0) / 180.0);
}
