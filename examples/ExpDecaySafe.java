// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_java

public class ExpDecaySafe {
    public static double exp_decay_safe_java(double value, double rate, double t) {
        if (!Double.isFinite(value) || !Double.isFinite(rate) || !Double.isFinite(t)) {
            return Double.NaN;
        }
        if (t < 0.0) {
            return Double.NaN;
        }
        return value * Math.exp(-rate * t);
    }
}
