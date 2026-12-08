// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_java

public class StepUnclamped {
    public static double step_unclamped_java(double edge, double x, double width) {
        if (width <= 0.0) {
            return Double.NaN;
        }
        return (x - edge) / width + 0.5;
    }
}
