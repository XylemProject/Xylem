// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_java

public class RemapSafe {
    public static double remap_safe_java(double x, double in_min, double in_max, double out_min, double out_max) {
        if (!Double.isFinite(x) || !Double.isFinite(in_min) || !Double.isFinite(in_max) || !Double.isFinite(out_min) || !Double.isFinite(out_max)) {
            return Double.NaN;
        }
        if (in_min == in_max) { return Double.NaN; }
        return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
    }
}
