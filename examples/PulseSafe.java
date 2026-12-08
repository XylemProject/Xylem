// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_java

public class PulseSafe {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double pulse_safe_java(double x, double duty) {
        if (!Double.isFinite(x) || !Double.isFinite(duty)) {
            return Double.NaN;
        }
        if (duty <= 0.0 || duty >= 1.0) {
            return Double.NaN;
        }
        double r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return r < duty ? 1.0 : 0.0;
    }
}
