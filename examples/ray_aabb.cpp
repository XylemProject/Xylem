// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_cpp
// xylem:signature double(double, double, double, double, double, double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double ray_aabb_cpp(double rx, double ry, double rdx, double rdy, double ax, double ay, double aw, double ah) {
    double t_min = 0.0;
    double t_max = std::numeric_limits<double>::infinity();
    if (rdx == 0) {
        if (rx < ax || rx > ax + aw) {
            return -1.0;
        }
    } else {
        double t1 = (ax - rx) / rdx;
        double t2 = (ax + aw - rx) / rdx;
        if (t1 > t2) {
            std::swap(t1, t2);
        }
        t_min = std::max(t_min, t1);
        t_max = std::min(t_max, t2);
        if (t_min > t_max) {
            return -1.0;
        }
    }
    if (rdy == 0) {
        if (ry < ay || ry > ay + ah) {
            return -1.0;
        }
    } else {
        double t1 = (ay - ry) / rdy;
        double t2 = (ay + ah - ry) / rdy;
        if (t1 > t2) {
            std::swap(t1, t2);
        }
        t_min = std::max(t_min, t1);
        t_max = std::min(t_max, t2);
        if (t_min > t_max) {
            return -1.0;
        }
    }
    return t_min;
}
