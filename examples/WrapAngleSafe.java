// xylem:job xylem:math.wrap_angle_safe
// xylem:function wrap_angle_safe_java

public class WrapAngleSafe {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_angle_safe_java(double a) {
        if (!Double.isFinite(a)) {
            return Double.NaN;
        }
        final double pi = 3.14159265358979323846;
        final double tau = 2.0 * pi;
        double r = fmod(a + pi, tau);
        if (r < 0.0) { r += tau; }
        return r - pi;
    }
}
