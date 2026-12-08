// xylem:job xylem:math.square_wave
// xylem:function square_wave_java

public class SquareWave {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double square_wave_java(double x) {
        double r = fmod(x, 2.0);
        if (r < 0.0) { r += 2.0; }
        return r < 1.0 ? 1.0 : 0.0;
    }
}
