// xylem:job xylem:math.pingpong
// xylem:function pingpong_java

public class Pingpong {
    private static double fmod(double a, double b) {
        return a % b;
    }

    public static double pingpong_java(double x, double length) {
        double period = 2.0 * length;
        double r = fmod(x, period);
        if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
            r += period;
        }
        return Math.abs(r - length);
    }
}
