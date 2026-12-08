// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_java

public class SmootherstepUnclamped {
    public static double smootherstep_unclamped_java(double edge0, double edge1, double x) {
        if (edge0 == edge1) {
            return Double.NaN;
        }
        double t = (x - edge0) / (edge1 - edge0);
        return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
    }
}
