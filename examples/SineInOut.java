// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_java

public class SineInOut {
    public static double sine_in_out_java(double t) {
        return 0.5 * (1.0 - Math.cos(Math.acos(-1.0) * t));
    }
}
