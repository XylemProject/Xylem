// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_java

public class Exp10Safe {
    public static double exp10_safe_java(double x) {
        if (!Double.isFinite(x)) {
            return Double.NaN;
        }
        double result = Math.pow(10.0, x);
        if (!Double.isFinite(result)) {
            return Double.NaN;
        }
        return result;
    }
}
