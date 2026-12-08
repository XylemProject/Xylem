// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_java

public class Reflect2d {
    record Vec2(double x, double y) {}

    public static Vec2 reflect_2d_java(double vx, double vy, double nx, double ny) {
        double d = vx * nx + vy * ny;
        return new Vec2(vx - 2 * d * nx, vy - 2 * d * ny);
    }
}
