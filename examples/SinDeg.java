// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_java

public class SinDeg {
    public static double sin_deg_java(double d) {
        return Math.sin(d * (Math.acos(-1.0) / 180.0));
    }
}
