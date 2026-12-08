// xylem:job xylem:math.angle_diff
// xylem:function angle_diff_java

public class AngleDiff {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double angle_diff_java(double a, double b) {
        final double pi = 3.14159265358979323846;
        final double tau = 2.0 * pi;
        double r = fmod(b - a + pi, tau);
        if (r < 0.0) { r += tau; }
        return r - pi;
    }
}
