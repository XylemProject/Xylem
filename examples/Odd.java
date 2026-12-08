// xylem:job xylem:math.odd
// xylem:function odd_java
// xylem:returns optional_bool

public class Odd {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static int odd_java(double x) {
        double r = fmod(x, 2.0);
        if (r < 0.0) {
            r += 2.0;
        }
        return (r != 0.0) ? 1 : 0;
    }
}
