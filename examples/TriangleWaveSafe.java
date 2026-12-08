// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_java

public class TriangleWaveSafe {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double triangle_wave_safe_java(double x) {
        double r;
        if (!Double.isFinite(x)) { return Double.NaN; }
        r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return 1.0 - Math.abs(2.0 * r - 1.0);
    }
}
