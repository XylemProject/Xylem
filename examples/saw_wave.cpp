// xylem:job xylem:math.saw_wave
// xylem:function saw_wave_cpp
// xylem:signature double(double)

#include <cmath>

extern "C" double saw_wave_cpp(double x) {
    return x - std::floor(x);
}
