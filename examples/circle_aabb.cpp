// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_cpp
// xylem:signature int(double, double, double, double, double, double, double)
// xylem:returns optional_bool

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" int circle_aabb_cpp(double cx, double cy, double cr, double ax, double ay, double aw, double ah) {
    double nearest_x = std::min(std::max(cx, ax), ax + aw);
    double nearest_y = std::min(std::max(cy, ay), ay + ah);
    double dx = cx - nearest_x;
    double dy = cy - nearest_y;
    return dx * dx + dy * dy <= cr * cr ? 1 : 0;
}
