// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_java

public class HypotSafe {
    public static double hypot_safe_java(double a, double b) {
        if (!Double.isFinite(a) || !Double.isFinite(b)) { return Double.NaN; }
        return Math.hypot(a, b);
    }
}
