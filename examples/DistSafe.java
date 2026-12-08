// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_java

public class DistSafe {
    public static double dist_safe_java(double x1, double y1, double x2, double y2) {
        if (!Double.isFinite(x1) || !Double.isFinite(y1) || !Double.isFinite(x2) || !Double.isFinite(y2)) {
            return Double.NaN;
        }
        return Math.hypot(x2 - x1, y2 - y1);
    }
}
