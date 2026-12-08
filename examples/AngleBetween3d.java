// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_java

public class AngleBetween3d {
    public static double angle_between_3d_java(double x1, double y1, double z1, double x2, double y2, double z2) {
        double cx = y1 * z2 - z1 * y2;
        double cy = z1 * x2 - x1 * z2;
        double cz = x1 * y2 - y1 * x2;
        return Math.atan2(Math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2);
    }
}
