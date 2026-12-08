// xylem:job xylem:math.log10
// xylem:function log10_java

public class Log10 {
    public static double log10_java(double x) {
        if (x <= 0.0) {
            return Double.NaN;
        }
        return Math.log10(x);
    }
}
