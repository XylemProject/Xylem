// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_java

public class InverseLerpSafe {
    public static double inverse_lerp_safe_java(double a, double b, double x) {
        if (!Double.isFinite(a) || !Double.isFinite(b) || !Double.isFinite(x) || a == b) {
            return Double.NaN;
        }
        return (x - a) / (b - a);
    }
}
