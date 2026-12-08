// xylem:job xylem:math.circ_out
// xylem:function circ_out_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double circ_out_cpp(double t) {
    return std::sqrt(t);
}
