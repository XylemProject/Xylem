// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_java

public class LerpSafe {
    public static double lerp_safe_java(double start, double end, double t) {
        if (!Double.isFinite(start) || !Double.isFinite(end) || !Double.isFinite(t)) { return Double.NaN; }
        return start + (end - start) * t;
    }
}
