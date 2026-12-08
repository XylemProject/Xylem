// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_cpp
// xylem:signature double(double, double)

#include <cmath>

static double euclid_mod(double x, double period) {
    double r = std::fmod(x, period);
    if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
        r += period;
    }
    return r;
}

extern "C" double shortest_arc_deg_cpp(double a, double b) {
    const double turn = 360.0;
    double d = euclid_mod(b - a, turn);
    if (d > 180.0) {
        d -= turn;
    }
    return d;
}
