// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_java

public class SqrtSafe {
    public static double sqrt_safe_java(double x) {
        if (x < 0.0) { return Double.NaN; }
        return Math.sqrt(x);
    }
}
