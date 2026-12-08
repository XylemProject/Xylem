// xylem:job xylem:math.step
// xylem:function step_java

public class Step {
    public static double step_java(double edge, double x) {
        return (x < edge) ? 0.0 : 1.0;
    }
}
