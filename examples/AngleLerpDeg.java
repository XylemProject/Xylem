// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_java

public class AngleLerpDeg {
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

    public static double angle_lerp_deg_java(double a, double b, double t) {
        final double turn = 360.0;
        final double half = 180.0;
        double diff = euclid_mod(b - a + half, turn) - half;
        return euclid_mod(a + diff * t, turn);
    }
}
