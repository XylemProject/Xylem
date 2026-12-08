// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_java

public class CircleAabb {
    // Python's max(a, b) / min(a, b): keep a unless b is strictly greater / smaller.
    static double pyMax(double a, double b) {
        return b > a ? b : a;
    }

    static double pyMin(double a, double b) {
        return b < a ? b : a;
    }

    public static boolean circle_aabb_java(double cx, double cy, double cr, double ax, double ay, double aw, double ah) {
        double nearestX = pyMin(pyMax(cx, ax), ax + aw);
        double nearestY = pyMin(pyMax(cy, ay), ay + ah);
        double dx = cx - nearestX;
        double dy = cy - nearestY;
        return dx * dx + dy * dy <= cr * cr;
    }
}
