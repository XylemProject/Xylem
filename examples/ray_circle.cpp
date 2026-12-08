// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_cpp
// xylem:signature double(double, double, double, double, double, double, double)

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

extern "C" double ray_circle_cpp(double rx, double ry, double rdx, double rdy, double cx, double cy, double cr) {
    double fx = rx - cx;
    double fy = ry - cy;
    double c = fx * fx + fy * fy - cr * cr;
    if (c <= 0) {
        return 0.0;
    }
    double a = rdx * rdx + rdy * rdy;
    if (a == 0) {
        return -1.0;
    }
    double b = fx * rdx + fy * rdy;
    double disc = b * b - a * c;
    if (disc < 0) {
        return -1.0;
    }
    double t = (-b - std::sqrt(disc)) / a;
    if (t < 0) {
        return -1.0;
    }
    return t;
}
