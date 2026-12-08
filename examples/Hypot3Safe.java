// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_java

public class Hypot3Safe {
    public static double hypot3_safe_java(double a, double b, double c) {
        if (!Double.isFinite(a) || !Double.isFinite(b) || !Double.isFinite(c)) {
            return Double.NaN;
        }
        return Math.sqrt(a * a + b * b + c * c);
    }
}
