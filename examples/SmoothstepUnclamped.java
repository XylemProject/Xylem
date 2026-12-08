// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_java

public class SmoothstepUnclamped {
    public static double smoothstep_unclamped_java(double edge0, double edge1, double x) {
        if (edge0 == edge1) {
            return Double.NaN;
        }
        double t = (x - edge0) / (edge1 - edge0);
        return t * t * (3.0 - 2.0 * t);
    }
}
