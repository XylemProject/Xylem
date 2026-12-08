// xylem:job xylem:math.log_safe
// xylem:function log_safe_java

public class LogSafe {
    public static double log_safe_java(double x) {
        if (!Double.isFinite(x) || x <= 0.0) { return Double.NaN; }
        return Math.log(x);
    }
}
