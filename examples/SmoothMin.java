// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_java

public class SmoothMin {
    private static double fmax(double a, double b) {
        if (Double.isNaN(a)) { return b; }
        if (Double.isNaN(b)) { return a; }
        return Math.max(a, b);
    }

    private static double fmin(double a, double b) {
        if (Double.isNaN(a)) { return b; }
        if (Double.isNaN(b)) { return a; }
        return Math.min(a, b);
    }

    public static double smooth_min_java(double a, double b, double k) {
        if (k <= 0.0) {
            return fmin(a, b);
        }
        double h = fmax(k - Math.abs(a - b), 0.0) / k;
        return fmin(a, b) - h * h * k * 0.25;
    }
}
