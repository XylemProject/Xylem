// xylem:job xylem:math.log2
// xylem:function log2_java

public class Log2 {
    private static double log2(double x) {
        if (x > 0.0 && !Double.isInfinite(x)) {
            int e = Math.getExponent(x);
            if (e >= Double.MIN_EXPONENT && x == Math.scalb(1.0, e)) { return (double) e; }
        }
        return Math.log(x) / Math.log(2.0);
    }

    public static double log2_java(double x) {
        if (x <= 0.0) {
            return Double.NaN;
        }
        return log2(x);
    }
}
