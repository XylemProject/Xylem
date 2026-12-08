// xylem:job xylem:math.sinc
// xylem:function sinc_java

public class Sinc {
    public static double sinc_java(double x) {
        if (!Double.isFinite(x)) { return Double.NaN; }
        if (x == 0.0) { return 1.0; }
        return Math.sin(x) / x;
    }
}
