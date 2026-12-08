// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_java

public class AngleDiffDeg {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double angle_diff_deg_java(double a, double b) {
        final double turn = 360.0;
        final double half = 180.0;
        double r = fmod(b - a + half, turn);
        if (r < 0.0) { r += turn; }
        double d = r - half;
        if (d == -180.0) {
            d = 180.0;
        }
        return d;
    }
}
