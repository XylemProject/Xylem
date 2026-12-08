// xylem:job xylem:math.circ_in
// xylem:function circ_in_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double circ_in_cpp(double t) {
    return 1.0 - std::sqrt(1.0 - t);
}
