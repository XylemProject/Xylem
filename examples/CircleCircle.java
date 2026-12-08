// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_java

public class CircleCircle {
    public static boolean circle_circle_java(double c1x, double c1y, double r1, double c2x, double c2y, double r2) {
        double dx = c2x - c1x;
        double dy = c2y - c1y;
        double reach = r1 + r2;
        return dx * dx + dy * dy <= reach * reach;
    }
}
