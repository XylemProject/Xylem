// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_java

public class Exp2Safe {
    private static double exp2(double x) {
        return Math.pow(2.0, x);
    }

    public static double exp2_safe_java(double x) {
        if (!Double.isFinite(x)) {
            return Double.NaN;
        }
        double result = exp2(x);
        if (!Double.isFinite(result)) {
            return Double.NaN;
        }
        return result;
    }
}
