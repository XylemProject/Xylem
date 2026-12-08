// xylem:job xylem:math.triangle
// xylem:function triangle_java

public class Triangle {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double triangle_java(double x) {
        double r = fmod(x, 2.0);
        if (r < 0.0) { r += 2.0; }
        return Math.abs(r - 1.0);
    }
}
