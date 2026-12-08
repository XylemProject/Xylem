// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_java

public class AcosDeg {
    public static double acos_deg_java(double x) {
        if (x < -1.0 || x > 1.0) { return Double.NaN; }
        return Math.acos(x) * (180.0 / Math.acos(-1.0));
    }
}
