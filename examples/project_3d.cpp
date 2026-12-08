// xylem:job xylem:math.project_3d
// xylem:function project_3d_cpp
// xylem:signature Vec3(double, double, double, double, double, double)

struct Vec3 { double x; double y; double z; };

extern "C" Vec3 project_3d_cpp(double vx, double vy, double vz, double ox, double oy, double oz) {
    double denom = ox * ox + oy * oy + oz * oz;
    if (denom == 0) {
        return Vec3{0.0, 0.0, 0.0};
    }
    double scale = (vx * ox + vy * oy + vz * oz) / denom;
    return Vec3{scale * ox, scale * oy, scale * oz};
}
