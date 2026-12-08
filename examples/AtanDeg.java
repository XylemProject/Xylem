// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_java

public class AtanDeg {
    public static double atan_deg_java(double x) {
        if (!Double.isFinite(x)) { return Double.NaN; }
        return Math.atan(x) * (180.0 / Math.acos(-1.0));
    }
}
