// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_java

public class CbrtSafe {
    public static double cbrt_safe_java(double x) {
        if (!Double.isFinite(x)) {
            return Double.NaN;
        }
        return Math.copySign(Math.pow(Math.abs(x), 1.0 / 3.0), x);
    }
}
