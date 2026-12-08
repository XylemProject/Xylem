// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_java

public class Wrap180 {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_180_java(double d) {
        double r = fmod(d, 360.0);
        if (r < 0.0) { r += 360.0; }
        if (r > 180.0) { r -= 360.0; }
        return r;
    }
}
