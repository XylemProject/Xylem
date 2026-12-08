// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_java

public class CircInOut {
    public static double circ_in_out_java(double t) {
        if (t < 0.5) {
            return 0.5 * (1.0 - Math.sqrt(1.0 - 2.0 * t));
        }
        return 0.5 * (Math.sqrt(2.0 * t - 1.0) + 1.0);
    }
}
