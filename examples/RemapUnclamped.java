// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_java

public class RemapUnclamped {
    public static double remap_unclamped_java(double x, double in_min, double in_max, double out_min, double out_max) {
        if (in_min == in_max) {
            return Double.NaN;
        }
        return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min);
    }
}
