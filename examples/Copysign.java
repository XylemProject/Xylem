// xylem:job xylem:math.copysign
// xylem:function copysign_java

public class Copysign {
    public static double copysign_java(double x, double y) {
        if (!Double.isFinite(x) || !Double.isFinite(y)) { return Double.NaN; }
        if (y < 0.0) { return -Math.abs(x); }
        return Math.abs(x);
    }
}
