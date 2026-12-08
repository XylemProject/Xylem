// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_java

public class Reflect3d {
    record Vec3(double x, double y, double z) {}

    public static Vec3 reflect_3d_java(double vx, double vy, double vz, double nx, double ny, double nz) {
        double d = vx * nx + vy * ny + vz * nz;
        return new Vec3(vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz);
    }
}
