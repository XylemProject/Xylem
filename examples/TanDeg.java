// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_java

public class TanDeg {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double tan_deg_java(double d) {
        double r = fmod(d, 180.0);
        if (r < 0.0) { r += 180.0; }
        if (r == 90.0) { return Double.NaN; }
        return Math.tan(d * (Math.acos(-1.0) / 180.0));
    }
}
