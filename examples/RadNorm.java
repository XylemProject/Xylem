// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_java

public class RadNorm {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double rad_norm_java(double r) {
        final double tau = 6.28318530717958647692;
        double v = fmod(r, tau);
        if (v < 0.0) { v += tau; }
        return v;
    }
}
