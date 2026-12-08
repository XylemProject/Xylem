// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_java

public class AsinDeg {
    public static double asin_deg_java(double x) {
        if (x < -1.0 || x > 1.0) { return Double.NaN; }
        return Math.asin(x) * (180.0 / Math.acos(-1.0));
    }
}
