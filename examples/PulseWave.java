// xylem:job xylem:math.pulse_wave
// xylem:function pulse_wave_java

public class PulseWave {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double pulse_wave_java(double x, double duty) {
        if (duty <= 0.0 || duty >= 1.0) {
            return Double.NaN;
        }
        double r = fmod(x, 1.0);
        if (r < 0.0) { r += 1.0; }
        return r < duty ? 1.0 : 0.0;
    }
}
