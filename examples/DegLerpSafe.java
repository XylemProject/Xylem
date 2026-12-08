// xylem:job xylem:math.deg_lerp_safe
// xylem:function deg_lerp_safe_java

public class DegLerpSafe {
    private static double fmod(double a, double b) {
        return a % b;
    }

    private static double euclid_mod(double x, double period) {
        double r = fmod(x, period);
        if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
            r += period;
        }
        return r;
    }

    public static double deg_lerp_safe_java(double a, double b, double t) {
        if (!Double.isFinite(a) || !Double.isFinite(b) || !Double.isFinite(t)) {
            return Double.NaN;
        }
        final double turn = 360.0;
        final double half = 180.0;
        double d = euclid_mod(b - a + half, turn) - half;
        return a + d * t;
    }
}
