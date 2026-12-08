// xylem:job xylem:math.cbrt
// xylem:function cbrt_java

public class Cbrt {
    public static double cbrt_java(double x) {
        return Math.copySign(Math.pow(Math.abs(x), 1.0 / 3.0), x);
    }
}
