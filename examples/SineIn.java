// xylem:job xylem:math.sine_in
// xylem:function sine_in_java

public class SineIn {
    public static double sine_in_java(double t) {
        return 1.0 - Math.cos(t * Math.acos(-1.0) / 2.0);
    }
}
