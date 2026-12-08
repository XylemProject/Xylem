// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_java

public class Normalize2d {
    record Vec2(double x, double y) {}

    public static Vec2 normalize_2d_java(double x, double y) {
        double length = Math.sqrt(x * x + y * y);
        if (length == 0) {
            return new Vec2(0.0, 0.0);
        }
        return new Vec2(x / length, y / length);
    }
}
