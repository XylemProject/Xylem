// xylem:job xylem:math.log1p
// xylem:function log1p_java

public class Log1p {
    public static double log1p_java(double x) {
        if (!Double.isFinite(x) || x <= -1.0) { return Double.NaN; }
        return Math.log1p(x);
    }
}
