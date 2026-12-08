// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_java

public class MixSafe {
    public static double mix_safe_java(double a, double b, double t) {
        if (!Double.isFinite(a) || !Double.isFinite(b) || !Double.isFinite(t)) {
            return Double.NaN;
        }
        return a + (b - a) * t;
    }
}
