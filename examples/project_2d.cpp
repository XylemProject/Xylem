// xylem:job xylem:math.project_2d
// xylem:function project_2d_cpp
// xylem:signature Vec2(double, double, double, double)

struct Vec2 { double x; double y; };

extern "C" Vec2 project_2d_cpp(double vx, double vy, double ox, double oy) {
    double denom = ox * ox + oy * oy;
    if (denom == 0) {
        return Vec2{0.0, 0.0};
    }
    double scale = (vx * ox + vy * oy) / denom;
    return Vec2{scale * ox, scale * oy};
}
