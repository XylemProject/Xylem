// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_java

public class Smoothstep01 {
    public static double smoothstep01_java(double t) {
        return t * t * (3.0 - 2.0 * t);
    }
}
