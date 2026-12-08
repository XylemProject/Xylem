// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_cpp
// xylem:signature Vec2(double, double, double, double)

struct Vec2 { double x; double y; };

extern "C" Vec2 reflect_2d_cpp(double vx, double vy, double nx, double ny) {
    double d = vx * nx + vy * ny;
    return Vec2{vx - 2 * d * nx, vy - 2 * d * ny};
}
