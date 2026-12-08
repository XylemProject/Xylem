// xylem:job xylem:math.hash01
// xylem:function hash01_java

public class Hash01 {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double hash01_java(double x) {
        double r = fmod(x * 0.1031, 1.0);
        if (r < 0.0) {
            r += 1.0;
        }
        return Math.abs(r);
    }
}
