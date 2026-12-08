// xylem:job xylem:math.trunc
// xylem:function trunc_java

public class Trunc {
    private static double trunc(double x) {
        return x < 0.0 ? Math.ceil(x) : Math.floor(x);
    }

    public static double trunc_java(double x) {
        if (!Double.isFinite(x)) { return Double.NaN; }
        return trunc(x);
    }
}
