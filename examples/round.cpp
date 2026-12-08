// xylem:job xylem:math.round
// xylem:function round_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double round_cpp(double x) {
    return std::floor(x + 0.5);
}
