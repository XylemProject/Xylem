// xylem:job xylem:math.clamp11
// xylem:function clamp11_java

public class Clamp11 {
    public static double clamp11_java(double x) {
        if (x < -1.0) { return -1.0; }
        if (x > 1.0) { return 1.0; }
        return x;
    }
}
