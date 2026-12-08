// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_java

public class Normalize3d {
    record Vec3(double x, double y, double z) {}

    public static Vec3 normalize_3d_java(double x, double y, double z) {
        double length = Math.sqrt(x * x + y * y + z * z);
        if (length == 0) {
            return new Vec3(0.0, 0.0, 0.0);
        }
        return new Vec3(x / length, y / length, z / length);
    }
}
