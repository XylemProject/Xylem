// xylem:job xylem:math.wrap_degrees
// xylem:function wrap_degrees_java

public class WrapDegrees {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_degrees_java(double d) {
        double r = fmod(d + 180.0, 360.0);
        if (r < 0.0) { r += 360.0; }
        return r - 180.0;
    }
}
