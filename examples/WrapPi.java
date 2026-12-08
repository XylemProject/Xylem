// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_java

public class WrapPi {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_pi_java(double a) {
        final double pi = 3.14159265358979323846;
        final double tau = 2.0 * pi;
        double r = fmod(a, tau);
        if (r < 0.0) { r += tau; }
        if (r > pi) { r -= tau; }
        return r;
    }
}
