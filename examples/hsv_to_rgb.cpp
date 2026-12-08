// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_cpp
// xylem:signature Rgb(double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

struct Rgb { double r; double g; double b; };

// Python float modulo: fmod, then shift into the sign of the divisor.
static double py_mod(double a, double b) {
    double m = std::fmod(a, b);
    if (m != 0.0 && ((b < 0.0) != (m < 0.0))) {
        m += b;
    }
    return m;
}

extern "C" Rgb hsv_to_rgb_cpp(double h, double s, double v) {
    if (s == 0) {
        return Rgb{v, v, v};
    }
    h = py_mod(h, 1.0) * 6.0;
    double i = std::floor(h);
    double f = h - i;
    double p = v * (1.0 - s);
    double q = v * (1.0 - s * f);
    double t = v * (1.0 - s * (1.0 - f));
    if (i == 0) {
        return Rgb{v, t, p};
    }
    if (i == 1) {
        return Rgb{q, v, p};
    }
    if (i == 2) {
        return Rgb{p, v, t};
    }
    if (i == 3) {
        return Rgb{p, q, v};
    }
    if (i == 4) {
        return Rgb{t, p, v};
    }
    return Rgb{v, p, q};
}
