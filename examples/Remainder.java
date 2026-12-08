// xylem:job xylem:math.remainder
// xylem:function remainder_java

public class Remainder {
    public static double remainder_java(double x, double y) {
        if (!Double.isFinite(x) || !Double.isFinite(y) || y == 0.0) { return Double.NaN; }
        return Math.IEEEremainder(x, y);
    }
}
