// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_java

public class AngleBetween2d {
    public static double angle_between_2d_java(double x1, double y1, double x2, double y2) {
        return Math.atan2(Math.abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2);
    }
}
