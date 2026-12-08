// xylem:job xylem:math.saw
// xylem:function saw_java

public class Saw {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double saw_java(double x) {
        double r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return r;
    }
}
