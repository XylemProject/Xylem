// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_java

public class LerpAngle {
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

    public static double lerp_angle_java(double a, double b, double t) {
        final double pi = 3.14159265358979323846;
        final double tau = 2.0 * pi;
        double d = euclid_mod(b - a + pi, tau) - pi;
        return a + d * t;
    }
}
