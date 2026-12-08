// xylem:job xylem:math.wrap_positive
// xylem:function wrap_positive_java

public class WrapPositive {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_positive_java(double x, double period) {
        double r = fmod(x, period);
        if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
            r += period;
        }
        return r;
    }
}
