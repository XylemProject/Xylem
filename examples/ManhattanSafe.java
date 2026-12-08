// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_java

public class ManhattanSafe {
    public static double manhattan_safe_java(double x1, double y1, double x2, double y2) {
        if (!Double.isFinite(x1) || !Double.isFinite(y1) || !Double.isFinite(x2) || !Double.isFinite(y2)) {
            return Double.NaN;
        }
        return Math.abs(x2 - x1) + Math.abs(y2 - y1);
    }
}
