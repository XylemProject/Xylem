// xylem:job xylem:math.pulse
// xylem:function pulse_java

public class Pulse {
    public static double pulse_java(double x, double low, double high) {
        return (low <= x && x <= high) ? 1.0 : 0.0;
    }
}
