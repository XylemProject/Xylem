// xylem:job xylem:math.fmod
// xylem:function fmod_java

public class Fmod {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double fmod_java(double x, double y) {
        if (!Double.isFinite(x) || !Double.isFinite(y) || y == 0.0) { return Double.NaN; }
        return fmod(x, y);
    }
}
