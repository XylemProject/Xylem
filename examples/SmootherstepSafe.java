// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_java

public class SmootherstepSafe {
    public static double smootherstep_safe_java(double edge0, double edge1, double x) {
        if (!Double.isFinite(edge0) || !Double.isFinite(edge1) || !Double.isFinite(x)) { return Double.NaN; }
        if (edge0 == edge1) { return Double.NaN; }
        double t = (x - edge0) / (edge1 - edge0);
        if (t < 0.0) { return 0.0; }
        if (t > 1.0) { return 1.0; }
        return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
    }
}
