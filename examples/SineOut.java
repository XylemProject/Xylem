// xylem:job xylem:math.sine_out
// xylem:function sine_out_java

public class SineOut {
    public static double sine_out_java(double t) {
        return Math.sin(t * Math.acos(-1.0) / 2.0);
    }
}
