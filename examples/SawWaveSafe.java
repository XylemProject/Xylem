// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_java

public class SawWaveSafe {
    public static double saw_wave_safe_java(double x) {
        if (!Double.isFinite(x)) {
            return Double.NaN;
        }
        return x - Math.floor(x);
    }
}
