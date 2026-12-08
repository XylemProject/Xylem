// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_java

public class DampSafe {
    public static double damp_safe_java(double current, double target, double rate, double dt) {
        if (!Double.isFinite(current) || !Double.isFinite(target) || !Double.isFinite(rate) || !Double.isFinite(dt)) {
            return Double.NaN;
        }
        if (dt <= 0.0) {
            return Double.NaN;
        }
        return current + (target - current) * (1.0 - Math.exp(-rate * dt));
    }
}
