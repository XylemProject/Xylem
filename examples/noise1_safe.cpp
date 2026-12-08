// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_cpp
// xylem:signature double(double)

#include <cmath>
#include <cstdint>

extern "C" double noise1_safe_cpp(double x) {
    double i, f, a, b, u;
    std::int64_t ii;
    if (!std::isfinite(x)) { return NAN; }
    i = std::floor(x);
    f = x - i;
    ii = (std::int64_t)i;
    a = (double)((std::int64_t)((__int128)ii * 1103515245 + 12345) & 0x7FFFFFFF) / (double)0x7FFFFFFF;
    b = (double)((std::int64_t)((__int128)(ii + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / (double)0x7FFFFFFF;
    u = f * f * (3.0 - 2.0 * f);
    return a + (b - a) * u;
}
