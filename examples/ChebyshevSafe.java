// xylem:job xylem:math.chebyshev_safe
// xylem:function chebyshev_safe_java

public class ChebyshevSafe {
    private static double fmax(double a, double b) {
        if (Double.isNaN(a)) { return b; }
        if (Double.isNaN(b)) { return a; }
        return Math.max(a, b);
    }

    public static double chebyshev_safe_java(double x1, double y1, double x2, double y2) {
        if (!Double.isFinite(x1) || !Double.isFinite(y1) || !Double.isFinite(x2) || !Double.isFinite(y2)) {
            return Double.NaN;
        }
        return fmax(Math.abs(x2 - x1), Math.abs(y2 - y1));
    }
}
