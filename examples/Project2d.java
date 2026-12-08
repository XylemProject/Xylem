// xylem:job xylem:math.project_2d
// xylem:function project_2d_java

public class Project2d {
    record Vec2(double x, double y) {}

    public static Vec2 project_2d_java(double vx, double vy, double ox, double oy) {
        double denom = ox * ox + oy * oy;
        if (denom == 0) {
            return new Vec2(0.0, 0.0);
        }
        double scale = (vx * ox + vy * oy) / denom;
        return new Vec2(scale * ox, scale * oy);
    }
}
