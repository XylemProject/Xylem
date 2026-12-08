// xylem:job xylem:math.clamp01
// xylem:function clamp01_java

public class Clamp01 {
    public static double clamp01_java(double x) {
        if (x < 0.0) { return 0.0; }
        if (x > 1.0) { return 1.0; }
        return x;
    }
}
