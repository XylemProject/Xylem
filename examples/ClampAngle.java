// xylem:job xylem:math.clamp_angle
// xylem:function clamp_angle_java

public class ClampAngle {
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

    public static double clamp_angle_java(double a, double lo, double hi) {
        final double turn = 360.0;
        double span = euclid_mod(hi - lo, turn);
        double off = euclid_mod(a - lo, turn);
        if (off <= span) {
            return euclid_mod(lo + off, turn);
        }
        if (off - span <= turn - off) {
            return euclid_mod(hi, turn);
        }
        return euclid_mod(lo, turn);
    }
}
