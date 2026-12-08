// xylem:job xylem:math.deg_norm
// xylem:function deg_norm_java

public class DegNorm {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double deg_norm_java(double d) {
        double r = fmod(d, 360.0);
        if (r < 0.0) { r += 360.0; }
        return r;
    }
}
