// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_java

public class GainSafe {
    public static double gain_safe_java(double x) {
        if (!Double.isFinite(x)) {
            return Double.NaN;
        }
        if (x < 0.5) {
            return 0.5 * Math.sqrt(2.0 * x);
        }
        return 1.0 - 0.5 * Math.sqrt(2.0 * (1.0 - x));
    }
}
