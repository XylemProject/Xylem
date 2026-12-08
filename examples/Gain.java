// xylem:job xylem:math.gain
// xylem:function gain_java

public class Gain {
    public static double gain_java(double x) {
        if (x < 0.5) {
            return 0.5 * Math.sqrt(2.0 * x);
        }
        return 1.0 - 0.5 * Math.sqrt(2.0 * (1.0 - x));
    }
}
