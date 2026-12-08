// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_java

public class PointInCircle {
    public static boolean point_in_circle_java(double px, double py, double cx, double cy, double cr) {
        double dx = px - cx;
        double dy = py - cy;
        return dx * dx + dy * dy <= cr * cr;
    }
}
