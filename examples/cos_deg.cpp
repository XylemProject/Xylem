// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double cos_deg_cpp(double d) {
    return std::cos(d * (std::acos(-1.0) / 180.0));
}
