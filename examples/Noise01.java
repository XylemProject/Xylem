// xylem:job xylem:math.noise01
// xylem:function noise01_java

public class Noise01 {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double noise01_java(double x) {
        double r = fmod(x * 12.9898, 1.0);
        if (r < 0.0) {
            r += 1.0;
        }
        return Math.abs(r);
    }
}
