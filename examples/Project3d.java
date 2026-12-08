// xylem:job xylem:math.project_3d
// xylem:function project_3d_java

public class Project3d {
    record Vec3(double x, double y, double z) {}

    public static Vec3 project_3d_java(double vx, double vy, double vz, double ox, double oy, double oz) {
        double denom = ox * ox + oy * oy + oz * oz;
        if (denom == 0) {
            return new Vec3(0.0, 0.0, 0.0);
        }
        double scale = (vx * ox + vy * oy + vz * oz) / denom;
        return new Vec3(scale * ox, scale * oy, scale * oz);
    }
}
