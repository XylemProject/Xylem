// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_java

public class CubicOut {
    public static double cubic_out_java(double t) {
        double u = 1.0 - t;
        return 1.0 - u * u * u;
    }
}
