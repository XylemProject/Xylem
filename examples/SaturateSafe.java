// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_java

public class SaturateSafe {
    public static double saturate_safe_java(double value) {
        if (!Double.isFinite(value)) {
            return Double.NaN;
        }
        if (value < 0.0) { return 0.0; }
        if (value > 1.0) { return 1.0; }
        return value;
    }
}
