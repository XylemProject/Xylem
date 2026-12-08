// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_cpp
// xylem:signature Vec3(double, double, double, double, double, double)

struct Vec3 { double x; double y; double z; };

extern "C" Vec3 reflect_3d_cpp(double vx, double vy, double vz, double nx, double ny, double nz) {
    double d = vx * nx + vy * ny + vz * nz;
    return Vec3{vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz};
}
