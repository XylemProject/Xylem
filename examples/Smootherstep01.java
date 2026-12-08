// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_java

public class Smootherstep01 {
    public static double smootherstep01_java(double t) {
        return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
    }
}
