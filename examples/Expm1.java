// xylem:job xylem:math.expm1
// xylem:function expm1_java

public class Expm1 {
    public static double expm1_java(double x) {
        if (!Double.isFinite(x)) { return Double.NaN; }
        return Math.expm1(x);
    }
}
