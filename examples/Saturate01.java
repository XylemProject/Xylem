// xylem:job xylem:math.saturate01
// xylem:function saturate01_java

public class Saturate01 {
    public static double saturate01_java(double x) {
        if (x < 0.0) { return 0.0; }
        if (x > 1.0) { return 1.0; }
        return x;
    }
}
