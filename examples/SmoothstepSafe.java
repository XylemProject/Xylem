// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_java

public class SmoothstepSafe {
    public static double smoothstep_safe_java(double edge0, double edge1, double x) {
        if (!Double.isFinite(edge0) || !Double.isFinite(edge1) || !Double.isFinite(x)) {
            return Double.NaN;
        }
        if (edge0 == edge1) {
            return Double.NaN;
        }
        double t = (x - edge0) / (edge1 - edge0);
        if (t < 0.0) { t = 0.0; }
        if (t > 1.0) { t = 1.0; }
        return t * t * (3.0 - 2.0 * t);
    }
}
