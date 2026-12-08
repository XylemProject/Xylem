// xylem:job xylem:math.bounce
// xylem:function bounce_java

public class Bounce {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double bounce_java(double x) {
        double r = fmod(x, 2.0);
        if (r < 0.0) { r += 2.0; }
        return 1.0 - Math.abs(r - 1.0);
    }
}
