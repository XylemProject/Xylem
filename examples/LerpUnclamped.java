// xylem:job xylem:math.lerp_unclamped
// xylem:function lerp_unclamped_java

public class LerpUnclamped {
    public static double lerp_unclamped_java(double a, double b, double t) {
        return a + (b - a) * t;
    }
}
