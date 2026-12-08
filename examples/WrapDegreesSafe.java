// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_java

public class WrapDegreesSafe {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double wrap_degrees_safe_java(double d) {
        double r;
        if (!Double.isFinite(d)) { return Double.NaN; }
        r = fmod(d + 180.0, 360.0);
        if (r < 0.0) { r += 360.0; }
        return r - 180.0;
    }
}
