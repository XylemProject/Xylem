// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_java

public class SmoothMax {
    private static double fmax(double a, double b) {
        if (Double.isNaN(a)) { return b; }
        if (Double.isNaN(b)) { return a; }
        return Math.max(a, b);
    }

    public static double smooth_max_java(double a, double b, double k) {
        if (k <= 0.0) {
            return fmax(a, b);
        }
        double h = fmax(k - Math.abs(a - b), 0.0) / k;
        return fmax(a, b) + h * h * k * 0.25;
    }
}
