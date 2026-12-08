// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_java

public class RotateVector2d {
    record Vec2(double x, double y) {}

    public static Vec2 rotate_vector_2d_java(double vx, double vy, double angle_radians) {
        double c = Math.cos(angle_radians);
        double s = Math.sin(angle_radians);
        return new Vec2(vx * c - vy * s, vx * s + vy * c);
    }
}
