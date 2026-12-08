// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_java

public class HypotDeg {
    public static double hypot_deg_java(double a, double b) {
        final double rad2deg = 180.0 / 3.14159265358979323846;
        double h = Math.hypot(a, b);
        if (h == 0.0) {
            return Double.NaN;
        }
        return Math.asin(a / h) * rad2deg;
    }
}
