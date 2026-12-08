// xylem:job xylem:math.dist
// xylem:function dist_java

public class Dist {
    public static double dist_java(double x1, double y1, double x2, double y2) {
        return Math.hypot(x2 - x1, y2 - y1);
    }
}
