// xylem:job xylem:math.triangle_wave
// xylem:function triangle_wave_java

public class TriangleWave {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double triangle_wave_java(double x) {
        double r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return 1.0 - Math.abs(2.0 * r - 1.0);
    }
}
