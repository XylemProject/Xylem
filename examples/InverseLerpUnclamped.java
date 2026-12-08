// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_java

public class InverseLerpUnclamped {
    public static double inverse_lerp_unclamped_java(double a, double b, double x) {
        if (a == b) {
            return Double.NaN;
        }
        return (x - a) / (b - a);
    }
}
