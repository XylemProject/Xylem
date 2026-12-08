// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_cpp
// xylem:signature Hsv(double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

struct Hsv { double h; double s; double v; };

// Python float modulo: fmod, then shift into the sign of the divisor.
static double py_mod(double a, double b) {
    double m = std::fmod(a, b);
    if (m != 0.0 && ((b < 0.0) != (m < 0.0))) {
        m += b;
    }
    return m;
}

extern "C" Hsv rgb_to_hsv_cpp(double r, double g, double b) {
    double high = std::max(std::max(r, g), b);
    double low = std::min(std::min(r, g), b);
    if (high == low) {
        return Hsv{0.0, 0.0, high};
    }
    double d = high - low;
    double s = d / high;
    double h;
    if (high == r) {
        h = py_mod((g - b) / d, 6.0);
    } else if (high == g) {
        h = (b - r) / d + 2.0;
    } else {
        h = (r - g) / d + 4.0;
    }
    return Hsv{h / 6.0, s, high};
}
