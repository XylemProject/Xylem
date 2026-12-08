// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_java

public class BiasSafe {
    public static double bias_safe_java(double x, double bias) {
        if (!Double.isFinite(x) || !Double.isFinite(bias)) {
            return Double.NaN;
        }
        return Math.pow(x, Math.log(bias) / Math.log(0.5));
    }
}
