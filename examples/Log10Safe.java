// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_java

public class Log10Safe {
    public static double log10_safe_java(double x) {
        if (!Double.isFinite(x) || x <= 0.0) { return Double.NaN; }
        return Math.log10(x);
    }
}
