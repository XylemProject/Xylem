// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_java

public class SquareWave1 {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double square_wave_1_java(double x) {
        double r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return r < 0.5 ? 1.0 : 0.0;
    }
}
